from django.shortcuts import render, HttpResponse

# Create your views here.



def home(request):
    
    context = "<h1>Welcome to the Task Manager</h1>"
    
    return HttpResponse(context)


def contact(request): 
    return render(request, "contact.html") 

def getform(request): 
    if request.method == "POST": 
        id=request.POST['id'] 
        name=request.POST['name'] 
    return HttpResponse("Name:{} UserID:{}".format(name, id)) 