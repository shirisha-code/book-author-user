from django.urls import path
from . import views

urlpatterns = [
    path('all',views.get_all_users, name = 'get-all-users'),
    path('<int:id>',views.get_by_id, name = 'get-by-id'),
    path('create/',views.create_user, name = 'create-user'),
    path('update/<int:id>/', views.update_user, name = 'update-user'),
    path('delete/<int:id>/', views.delete_user,name= 'delete-user')


]
