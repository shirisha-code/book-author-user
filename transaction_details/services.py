from .models import Transaction
from .serializers import  TransactionSerializer

class TransactionService:
    def getAllTransactions():
        transactionlist = list(Transaction.objects.all())
        return transactionlist
    
    def getTransactionById(id: int):
        transaction = Transaction.objects.get(id = id)
        return transaction
    
    def saveTransaction(data: Transaction):
        data.save()
        return data
    
    def UpdateTransaction(transaction: Transaction,data: any):
        transactionserializer = TransactionSerializer(transaction, data = data)
        if transactionserializer.is_valid():
            return transactionserializer.save()
        
    def deleteTransaction(id: int):
        transaction = Transaction.objects.get(id = id)
        transaction.delete()