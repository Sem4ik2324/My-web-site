from django.urls import path
from . import views

app_name = 'blog'
urlpatterns = [
    path('', views.blog, name='home'),
    path('email', views.email, name='email'),
    path('contacts', views.contacts, name='contacts')
    
]
