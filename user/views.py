from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import UserSerializer
from .serializers import UserUpdateSerializer
from .services import UserService

# Create your views here.
@api_view(['GET'])
def get_all_users(request):
    usersList = UserService.getAllUsers()
    userJson = UserSerializer(usersList,many = True).data
    return Response(userJson)

@api_view(['GET'])
def get_by_id(request,id):
    user = UserService.getUserById(id)
    userJson = UserSerializer(user).data
    return Response(userJson)

@api_view(['POST'])
def create_user(request):
    userJson = request.data
    userSerializer = UserSerializer(data = userJson)
    if not userSerializer.is_valid():
        return Response(status=400)
    user = User(**userSerializer.validated_data)
    saveUser = UserService.saveUser(user)
    userJson = UserSerializer(saveUser).data
    return Response(userJson,status=201)

@api_view(['PUT'])
def update_user(request,id):
    user = UserService.getUserById(id)
    userUpdateSerialiser = UserUpdateSerializer(user, data = request.data)
    if userUpdateSerialiser.is_valid():
        userUpdateSerialiser.save()
        return Response(userUpdateSerialiser.data)
    return Response(status=400)

@api_view(['DELETE'])
def delete_user(request,id):
    UserService.deleteUser(id)
    return Response(status=200)
