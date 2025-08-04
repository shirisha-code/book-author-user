from django.shortcuts import render
from .models import Transaction
from .serializers import TransactionCreateSerializer
from .serializers import TransactionSerializer
from .services import TransactionService
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
@api_view(['GET'])
def get_all_transactions(request):
    transactionlist = TransactionService.getAllTransactions()
    transactionJson = TransactionSerializer(transactionlist, many= True).data
    return Response(transactionJson)

@api_view(['GET'])
def get_transaction_by_id(request,id):
    transaction = TransactionService.getTransactionById(id)
    transactionJson = TransactionSerializer(transaction).data
    return Response(transaction)

@api_view(['POST'])
def create_transaction(request):
    transactionJson = request.data
    transactionCreateSerializer = TransactionCreateSerializer(data = transactionJson)
    if not transactionCreateSerializer.is_valid():
        return Response({'error': transactionCreateSerializer.errors},status=400)
    transaction = Transaction(**transactionCreateSerializer.validated_data)
    saveTransaction = TransactionService.saveTransaction(transaction)
    transactionJson = TransactionSerializer(saveTransaction).data
    return Response(transactionJson,status =201)

# @api_view(['PUT'])
# def update_transaction(request,id):
#     transaction = TransactionService.getTransactionById(id)
#     transactionUpdateSerializer = TransactionCreateSerializer(transaction, data = request.data)
#     if transactionUpdateSerializer.is_valid():
#         transactionUpdateSerializer.save()
#         return Response(transactionUpdateSerializer.data)
#     return Response(status=400)

@api_view(['DELETE'])
def delete_transaction(request,id):
    TransactionService.deleteTransaction(id)
    return Response(status=204)