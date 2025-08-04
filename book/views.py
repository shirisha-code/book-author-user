from django.shortcuts import render
from .models import Book
from .serializers import BookSerializer
from . serializers import BookCreateSerializer
from .serializers import BookUpdateSerializer
from .services import BooKService
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import BookStatus

# Create your views here.
@api_view(['GET'])
def get_all_books(request):
    booklist=BooKService.getAllBooks()
    bookJson = BookSerializer(booklist,many = True).data
    return Response(bookJson)

@api_view(['GET'])
def get_book_by_id(request,id):
    try:
        book = BooKService.getBookById(id)
        bookJson = BookSerializer(book).data
        return Response(bookJson)
    except Exception as e:
        return Response({"error": f"{e}"},status=400)

@api_view(['POST'])
def create_book(request):
    bookJson = request.data
    bookCreateSerializer = BookCreateSerializer(data=bookJson)
    if not bookCreateSerializer.is_valid():
        return Response({'error': bookCreateSerializer.errors},status= 400)
    authors = bookCreateSerializer.validated_data.pop('authors')
    book = Book(**bookCreateSerializer.validated_data)
    book.status = BookStatus.AVAILABLE
    saveBook = BooKService.saveBook(book)

    if authors:
        saveBook.authors.set(authors)

    bookJson = BookSerializer(saveBook).data
    return Response(bookJson,status = 201)

@api_view(['PUT'])
def update_book(request,id):
    book = BooKService.getBookById(id)
    bookUpdateSerializer = BookUpdateSerializer(book,data=request.data)
    if bookUpdateSerializer.is_valid():
        bookUpdateSerializer.save()
        return Response(bookUpdateSerializer.data)
    return Response(status=400)

@api_view(['DELETE'])
def delete_book(request,id):
    BooKService.deleteBook(id)
    return Response(status=204)