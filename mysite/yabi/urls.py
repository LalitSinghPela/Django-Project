from django.contrib import admin 
from django.urls import path,include

from yabi import views

urlpatterns = [
   path("",views.index,name="home"),
   path("index",views.index,name="home"),
]