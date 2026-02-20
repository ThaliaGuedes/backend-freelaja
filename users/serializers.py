from rest_framework import serializers
from .models import User

class WorkerSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "email", "city")