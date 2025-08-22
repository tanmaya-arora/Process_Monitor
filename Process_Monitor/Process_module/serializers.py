from rest_framework import serializers
from .models import UserDetails,ProcessesDetails


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDetails
        fields = '__all__'

class ProcessesSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProcessesDetails
        fields = '__all__'
