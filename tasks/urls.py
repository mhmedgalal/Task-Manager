from django.urls import path
from . import views

urlpatterns = [
path('',views.task_list,name='tasks'),
path('add_task/',views.add_task,name='add_task'),
path('update_task/<int:pk>/',views.update_task,name='update_task'),
path('delete_task/<int:pk>/',views.delete_task,name='delete_task'),
path('task_details/<int:pk>/',views.task_details,name='task_details'),
]
