from django.db import models
from django.core.validators import EmailValidator

# Create your models here.

class User(models.Model):
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    phone = models.IntegerField()
    

    def __str__(self):
        return self.name
     
