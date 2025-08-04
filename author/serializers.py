from rest_framework import serializers

from .models import Author

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'

class AuthorUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['name','Bio','email','DOB']
        extra_kwargs = {
            'name': {'required': True},
            'Bio' : {'required':False},
            'email' : {'required':False},
            'DOB': {'required': False}
        }
        
