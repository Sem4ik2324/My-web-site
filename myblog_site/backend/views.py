from django.shortcuts import render
from django.http import HttpResponse

def backend(request):
    return render(request, 'footer/footer.html')


