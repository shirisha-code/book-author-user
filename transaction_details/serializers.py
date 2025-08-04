from  transaction_details.models import Transaction
from rest_framework import serializers

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'

class TransactionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['user','book','type','status']
        extra_kwargs = {
            
            'user': {'required': True},
            'book': {'required': True},
            'type': {'required': True},
            'status': {'required': True}
        }
        