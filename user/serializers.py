from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['name','email','password','phone']
        extra_kwargs = {
            'name': {'required': False},
            'email': {'required': True},
            'password': {'required': True},
            'phone': {'required': False}
        }
