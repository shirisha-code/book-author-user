from django.urls import path
from . import views

urlpatterns = [
    path('all', views.get_all_transactions, name = 'get-all-transactions'),
    path('<int:id>',views.get_transaction_by_id, name='get-transaction-by-id'),
    path('create/',views.create_transaction, name = 'create-transaction'),
    # path('update/<int:id>/', views.update_transaction, name = 'update-transaction'),
    path('delete/<int:id>/', views.delete_transaction, name = 'delete-transaction')


]