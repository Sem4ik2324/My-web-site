from django.shortcuts import render
from django.http import HttpResponse

def blog(request):
    return render(request, 'blog/blog.html')
    #return HttpResponse("Hello blog")

def email(request):
    return render(request, 'blog/email.html' )
    
def contacts(request):
    return render(request, 'blog/contacts.html' )