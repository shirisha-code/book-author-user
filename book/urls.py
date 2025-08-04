from django.urls import path
from . import views
urlpatterns = [
    path('all', views.get_all_books, name = 'get-all-books'),
    path('<int:id>',views.get_book_by_id, name ='get-book-by-id'),
    path('create/',views.create_book, name = 'create-book'),
    path('update/<int:id>/', views.update_book, name = 'update-book'),
    path('delete/<int:id>/', views.delete_book, name = 'delete-book')


]