from book.models import Book
from rest_framework import serializers

from author.serializers import AuthorSerializer

class BookSerializer(serializers.ModelSerializer):
    authors = AuthorSerializer(many=True)
    class Meta:
        model = Book
        fields = '__all__'

class BookCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['name','price','isbn','publish_date','pages','authors']
        extra_kwargs = {
            'name': {'required': True},
            'isbn': {'required': True},
            'price': {'required': True},
            'pages': {'required' : True},
            'publish_date': {'required': False},
            'authors':{'required':True},
        }
    
    # PRICE > 0
    def validate_price(self,price):
        if price>0:
            return True
        raise serializers.ValidationError('price should be greater than 0')
    # PAGES > 0
    def validate_pages(self,pages):
        if pages>0:
            return True
        raise serializers.ValidationError('pages should be greater than 0')
    
    # PUBLISHED DATE > TODAY
    # def validate_publish_date(self,publish_date):
    #     if publish_date<today():
    #         return True
    #     raise serializers.ValidationError('publish_date should be lesser than today')




class BookUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['name','isbn','price','publish_date','pages','status']
        extra_kwargs = {
            'name': {'required': False},
            'isbn': {'required': True},
            'price': {'required': False},
            'pages': {'required' : False},
            'publish_date': {'required': False},
            'status': {'required':True}
        }

    
    # PRICE > 0
    def validate_price(self,price):
        if price>0:
            return True
        raise serializers.ValidationError('price should be greater than 0')
    # PAGES > 0
    def validate_pages(self,pages):
        if pages>0:
            return True
        raise serializers.ValidationError('pages should be greater than 0')
    
    # PUBLISHED DATE > TODAY
    def validate_publish_date(self,publish_date):
        if publish_date<today():
            return True
        raise serializers.ValidationError('publish_date should be lesser than today')
    