from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth.models import User
def index(request):
     return render(request,"index.html")
def login(request):
     if request.method=="post":
          # if user has entered correct credentials
     return render(request,"login.html")
def logout(request):
     return render(request,"index.html")