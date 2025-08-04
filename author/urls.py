from django.urls import path
from . import views

urlpatterns = [ 
    path('all' ,views.get_all_authors, name = 'get-all-authors'),
    path('<int:id>' ,views.get_by_id, name = 'get-by-id'), 
    path('create/' ,views.create_author, name = 'create-author'),
    path('update/<int:id>/' ,views.update_author, name = 'update-author'),
    path('delete/<int:id>/' ,views.delete_author, name = 'delete-author')

]
