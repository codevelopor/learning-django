from django.urls import path
from . import views


urlpatterns=[ 
    path('homepage/home',views.home,name='home'),
    path('homepage/projects',views.projects,name='projects'),
    path('',views.home,name='home')
    ]