from django.contrib import admin
from django.urls import path,include
from son import views
urlpatterns = [
    path("",views.index,name="home"),
    path("index",views.index,name="home"),
    path("contact",views.contact,name="contact"),
    path("about",views.about,name="about"),
    path("services",views.services,name="services"),
    path("docs",views.docs,name="docs"),
]
