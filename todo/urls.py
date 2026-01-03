from django.urls import path
from . import views


urlpatterns = [
    # Define your URL patterns here 
    # for class based views
    path('', views.TaskListView.as_view(), name='home'),
    path('add/', views.TaskCreateView.as_view(), name='addtask'),
    path('update/<int:pk>/', views.TaskUpdateView.as_view(), name='updatetask'),
    path('delete/<int:pk>/', views.TaskDeleteView.as_view(), name='deletetask'),    
    # for function based views
     
    # path('', views.home, name='home'),    
    # path('update/<int:id>/', views.updateTask, name='updatetask'),
    # path('delete/<int:id>/', views.deleteTask, name='deletetask'),
]
