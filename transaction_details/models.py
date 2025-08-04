from django.db import models
from django.utils import timezone
from book.models import Book
from user.models import User

class TransactionStatus(models.TextChoices):
    SUCCESS = "SUCCESS"
    FAIL = "FAIL"


class TransactionType(models.TextChoices):
    RETURN = "RETURN"
    BORROW = "BORROW"

# Create your models here.
class Transaction(models.Model):
    transaction_date = models.DateTimeField(auto_now=True)

    status = models.CharField(
        choices=TransactionStatus.choices,
        default=TransactionStatus.FAIL,
        max_length=7
    )
    type = models.CharField(choices=TransactionType.choices, default=TransactionType.BORROW, max_length=6)
    book = models.ForeignKey(Book,on_delete = models.CASCADE, default= None)
    user = models.ForeignKey(User,on_delete=models.CASCADE, default=None)



