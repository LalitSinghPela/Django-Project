from django.shortcuts import render, HttpResponse
from datetime import datetime
from home.models import Contact
from django.contrib import messages

# Create your views here.
def index(request):
	context={
	 "variable":"gamer is me",
	 # "variable2":"me is a nice"
	}
	
	return render(request,"index.html",context)
	# return HttpResponse("this is home page")

def about(request):
	return render(request,"about.html")
	# return HttpResponse("this is about page")

def contact(request):
	if request.method == "POST":
		name=request.POST.get('name')
		email=request.POST.get('email')
		phone=request.POST.get('phone')
		# desc=request.POST.get('desc')
		contact=Contact(name=name ,email=email,phone=phone,date=datetime.today()) #,desc=desc
		contact.save()
		messages.success(request, 'message has been sent')
	return render(request,"contact.html")

	# return HttpResponse("this is contact page")

def services(request):
	return render(request,"services.html")
	# return HttpResponse("this is services page")