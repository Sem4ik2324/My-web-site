from django.shortcuts import render
from django.http import HttpResponse

def start_page(request):
    #return HttpResponse("Hello everyone")
    return render(request, 'start_page/start_page.html', context={'who': 'friend',})
