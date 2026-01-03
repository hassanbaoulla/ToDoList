from django.urls import path
from . import views

urlpatterns = [
    # Define your URL patterns here 
    path('', views.home, name='home'),  
    path('update/<int:id>/', views.updateTask, name='updatetask'),
    path('delete/<int:id>/', views.deleteTask, name='deletetask'),
]
