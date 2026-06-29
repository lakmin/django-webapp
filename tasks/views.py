from django.shortcuts import render, HttpResponse

# Create your views here.



def home(request):
    
    context = "<h1>Welcome to the Task Manager</h1>"
    
    return HttpResponse(context)