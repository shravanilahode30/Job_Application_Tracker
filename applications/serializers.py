from rest_framework import serializers
from .models import Application

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ['id', 'company_name', 'role_title', 'status', 'applied_date', 'source', 'notes', 'created_at', 'user']
        read_only_fields = ['user', 'created_at']