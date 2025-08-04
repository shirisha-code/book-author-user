from django.shortcuts import render

from author.services import AuthorService
from .models import Author
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import AuthorSerializer
from rest_framework import status
from author.serializers import AuthorUpdateSerializer
from django.core.exceptions import ObjectDoesNotExist


# Create your views here.
@api_view(['GET'])
def get_all_authors(request):
    authorsList = AuthorService.getAllAuthors()
    authorsJson = AuthorSerializer(authorsList, many = True).data
    return Response(authorsJson)

@api_view(['GET'])
def get_by_id(request,id):
    try:
        author = AuthorService.getAuthorById(id)
        authorJson = AuthorSerializer(author).data
        return Response(authorJson)
    except ObjectDoesNotExist as e:
        return Response({"error": f"{e}" },status=404)


@api_view(['POST'])
def create_author(request):
    # serializer = AuthorSerializer(data=request.data)
    # if serializer.is_valid():
    #     serializer.save()
    #     return Response(serializer.data,status=201)
    # return Response(serializer.errors,status=400)

    authorJson = request.data
    authorSerializer = AuthorSerializer(data = authorJson)
    if not authorSerializer.is_valid():
        return Response(status=400)
    author = Author(**authorSerializer.validated_data)
    savedAuthor = AuthorService.saveAuthor(author)
    authorJson = AuthorSerializer(savedAuthor).data
    return Response(authorJson, status=201)

@api_view(['PUT'])
def update_author(request,id):
    # try:
    #     author = Author.objects.get(id)
    # except Author.DoesNotExist:
    #     return Response({'error':'Author not found'},status=404)
    # serializer = AuthorSerializer(author,data = request.data)
    # if serializer.is_valid():
    #     serializer.save()
    #     return Response(serializer.data)
    # return Response(serializer.errors,status = 400)
    # authorJson = request.data
    # authorSerializer = UpdateSerializer(data=authorJson)
    # if not authorSerializer.is_valid():
    #     return Response(status=400)
    # author = AuthorService.updateAuthor(id, authorSerializer.validated_data)
    # return Response(AuthorSerializer(author).data)
    author = AuthorService.getAuthorById(id)
    # authorUpdateSerialiser = AuthorUpdateSerializer(author, data = request.data)
    # if not authorUpdateSerialiser.is_valid():
    #     return Response(status=400)
    # author = AuthorService.updateAuthor(author, authorUpdateSerialiser.validated_data)
    # return Response(AuthorSerializer(author).data)
    
    authorUpdateSerialiser = AuthorUpdateSerializer(author, data = request.data)
    if authorUpdateSerialiser.is_valid():
        authorUpdateSerialiser.save()
        return Response(authorUpdateSerialiser.data)
    return Response(status=400)

@api_view(['DELETE'])
def delete_author(request,id):
    # try:
    #     author=Author.objects.get(id)
    # except Author.DoesNotExist:
    #     return Response({'errors':'Author not found'},status = 404)
    # author.delete()
    # return Response(status = 204)
    AuthorService.deleteAuthor(id)
    return Response(status=204)