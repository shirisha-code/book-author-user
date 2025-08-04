from .models import Book
from .serializers import BookSerializer
from django.core.exceptions import  ObjectDoesNotExist

class BooKService:
    def getAllBooks():
        booklist = list(Book.objects.all())
        return booklist
    
    def getBookById(id: int):
        try:
            book = Book.objects.get(id = id)
            return book
        except Book.DoesNotExist:
            raise ObjectDoesNotExist('Book with Id {id} doesn\'t exist')
    
    def saveBook(data: Book):
        data.save()
        return data
    
    def updateBook(book: Book, data: any):
        bookserializer = BookSerializer(book, data = data)
        if bookserializer.is_valid():
            return bookserializer.save()
        
    def deleteBook(id: int):
        book = Book.objects.get(id = id)
        book.delete()
