import jwt
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from django.conf import settings
from django.contrib.auth import get_user_model
import requests
from jwt.algorithms import RSAAlgorithm

User = get_user_model()

class ClerkAuthentication(BaseAuthentication):
    def get_jwks(self):
        frontend_api = getattr(settings, 'CLERK_FRONTEND_API', None)
        if not frontend_api:
            raise AuthenticationFailed("CLERK_FRONTEND_API is not configured in Django settings.")
        
        jwks_url = f"{frontend_api}/.well-known/jwks.json"
        response = requests.get(jwks_url)
        if response.status_code != 200:
            raise AuthenticationFailed("Failed to fetch JWKS from Clerk.")
        return response.json()

    def get_clerk_user(self, clerk_id):
        secret_key = getattr(settings, 'CLERK_SECRET_KEY', None)
        if not secret_key:
            raise AuthenticationFailed("CLERK_SECRET_KEY is not configured.")
            
        headers = {'Authorization': f'Bearer {secret_key}'}
        response = requests.get(f'https://api.clerk.com/v1/users/{clerk_id}', headers=headers)
        if response.status_code != 200:
            raise AuthenticationFailed("Failed to fetch user from Clerk API.")
        return response.json()

    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return None
            
        token = auth_header.split(' ')[1]
        
        try:
            unverified_header = jwt.get_unverified_header(token)
            kid = unverified_header.get('kid')
            
            jwks = self.get_jwks()
            
            rsa_key = {}
            for key in jwks.get('keys', []):
                if key['kid'] == kid:
                    rsa_key = {
                        'kty': key['kty'],
                        'kid': key['kid'],
                        'use': key['use'],
                        'n': key['n'],
                        'e': key['e']
                    }
                    break
                    
            if not rsa_key:
                raise AuthenticationFailed("Invalid token key.")
                
            public_key = RSAAlgorithm.from_jwk(rsa_key)
            
            payload = jwt.decode(
                token,
                public_key,
                algorithms=['RS256']
            )
            
            clerk_id = payload.get('sub')
            
            # Since Clerk tokens don't include email by default, we fetch it securely
            clerk_user_data = self.get_clerk_user(clerk_id)
            
            email = None
            for email_obj in clerk_user_data.get('email_addresses', []):
                if email_obj.get('id') == clerk_user_data.get('primary_email_address_id'):
                    email = email_obj.get('email_address')
                    break
                    
            if not email:
                if len(clerk_user_data.get('email_addresses', [])) > 0:
                    email = clerk_user_data['email_addresses'][0]['email_address']
                else:
                    raise AuthenticationFailed("No email found in Clerk user.")
            
            # Match by email to preserve existing users or create new ones
            user, created = User.objects.get_or_create(
                email=email,
                defaults={
                    'username': email.split('@')[0] + str(clerk_user_data.get('created_at') or ''),
                    'first_name': clerk_user_data.get('first_name') or '',
                    'last_name': clerk_user_data.get('last_name') or ''
                }
            )
            
            # Sync role from Clerk metadata to Django user
            clerk_role = None
            unsafe_meta = clerk_user_data.get('unsafe_metadata') or {}
            public_meta = clerk_user_data.get('public_metadata') or {}
            clerk_role = public_meta.get('role') or unsafe_meta.get('role')
            
            if clerk_role and clerk_role in ['ADMIN', 'RESTAURANT_OWNER', 'CUSTOMER']:
                if user.role != clerk_role:
                    user.role = clerk_role
                    user.save(update_fields=['role'])
            
            # Auto-create a Restaurant for RESTAURANT_OWNER users if they don't have one
            if user.role == 'RESTAURANT_OWNER':
                from apps.core.models import Restaurant
                if not Restaurant.objects.filter(owner=user).exists():
                    Restaurant.objects.create(
                        owner=user,
                        name=f"{user.first_name or user.email.split('@')[0]}'s Restaurant",
                        is_active=True
                    )
            
            return (user, token)
            
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed('Token has expired.')
        except jwt.DecodeError:
            raise AuthenticationFailed('Error decoding token.')
        except Exception as e:
            raise AuthenticationFailed(str(e))
