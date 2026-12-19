from rest_framework import serializers
from .models import PaymentIntentRecord

class PaymentIntentRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentIntentRecord
        fields = '__all__'
