from rest_framework import viewsets, permissions
from .models import POSSyncLog, POSMapping
from rest_framework.serializers import ModelSerializer

class POSSyncLogSerializer(ModelSerializer):
    class Meta:
        model = POSSyncLog
        fields = '__all__'

class POSMappingSerializer(ModelSerializer):
    class Meta:
        model = POSMapping
        fields = '__all__'

class POSSyncLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = POSSyncLog.objects.all()
    serializer_class = POSSyncLogSerializer
    permission_classes = [permissions.IsAdminUser]

class POSMappingViewSet(viewsets.ModelViewSet):
    queryset = POSMapping.objects.all()
    serializer_class = POSMappingSerializer
    permission_classes = [permissions.IsAdminUser]
