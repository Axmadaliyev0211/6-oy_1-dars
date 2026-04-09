"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.http import HttpRequest,HttpResponse

def home(request: HttpRequest):
    return HttpResponse('<h1>Salom dunyo</h1>')

def menu(request: HttpRequest):
    return HttpResponse("<div style='background-color: blue; '><h1 style='color: green;', align='center'>Ro'yxatdan o'tish</h1></div>")

def user(request: HttpRequest):
    return HttpResponse("<div style='background-color: yellow; border: 1px solid black; margin-top: 100px; margin-left: 550px;  width: 30%;', align='center'> <h1 style='color: blue;'>Fullname: Xojiakbar Axmadaliyev , Birth: 11.02.2005</h1> </div>")

def register(request: HttpRequest):
    return HttpResponse("<h2 style='color: green;''>Ismingizni kiriting</h2> <input type='text' placeholder='Ism' style='width: 25%;'><br> <h2 style='color: green;'>Familiyangizni kiriting</h2> <input type='text' placeholder='Familiya' style='width: 25%;'>")

def text(request: HttpRequest):
    return HttpResponse("<p>Lorem Ipsum comes from sections 1.10.32 and 1.10.33 of 'de Finibus Bonorum et Malorum'</p>")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', home),
    path('menu/', menu),
    path('user/', user),
    path('register/', register),
    path('text/', text)
]
