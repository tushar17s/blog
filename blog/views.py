#from django.http import HttpResponse
from django.shortcuts import render
def home(request) :
    #return HttpResponse("hey , i am here")
    return render(request, "home.html")
def about(request) :
    #return HttpResponse("i am your first web app")
    return render(request, "about.html")
