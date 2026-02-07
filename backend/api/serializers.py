from rest_framework import serializers
from .models import Dataset
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class DatasetSerializer(serializers.ModelSerializer):
    equipment_distribution = serializers.SerializerMethodField()
    raw_data = serializers.SerializerMethodField()

    class Meta:
        model = Dataset
        fields = [
            'id', 'filename', 'uploaded_at', 'total_count',
            'avg_flowrate', 'avg_pressure', 'avg_temperature',
            'equipment_distribution', 'raw_data'
        ]

    def get_equipment_distribution(self, obj):
        return obj.get_equipment_distribution()

    def get_raw_data(self, obj):
        return obj.get_raw_data()


class DatasetListSerializer(serializers.ModelSerializer):
    equipment_distribution = serializers.SerializerMethodField()

    class Meta:
        model = Dataset
        fields = [
            'id', 'filename', 'uploaded_at', 'total_count',
            'avg_flowrate', 'avg_pressure', 'avg_temperature',
            'equipment_distribution'
        ]

    def get_equipment_distribution(self, obj):
        return obj.get_equipment_distribution()
