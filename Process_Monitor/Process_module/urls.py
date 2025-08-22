from .views import *
from django.urls import path

urlpatterns = [
    path('',users_list,name='list-of-users'),
    path('hello/',hello_world,name='hello'),
    path('users/',list_users,name='list-all-users'),
    path('users/<int:pk>',list_single_user,name='list-single-user'),
    path('users/<int:pk>/processinfo/',list_user_processes,name='show-processes-by-user'),
    path('users/<int:pk>/systeminfo/',list_system_info,name='show-system-info')
]
