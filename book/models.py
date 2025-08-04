from django.db import models
from django.utils import timezone
from author.models import Author

class BookStatus(models.TextChoices):
    AVAILABLE = "AVAILABLE"
    UNAVAILABLE = "UNAVAILABLE"


# Create your models here.
class Book(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    isbn = models.CharField(max_length=100,unique=True)
    publish_date = models.DateTimeField()
    pages = models.IntegerField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    authors = models.ManyToManyField(Author)
    status = models.CharField(choices=BookStatus.choices,default=BookStatus.AVAILABLE,max_length=11)
    

    def __str__(self):
        return self.name
    