from .models import Trip
from user.models import User
from rest_framework import serializers

class TripSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trip
        exclude = ['created_at', 'updated_at']