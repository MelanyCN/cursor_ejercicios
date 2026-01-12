
from django.contrib import admin
from django.http import HttpResponse
from django.urls import path

def index(request):
    return HttpResponse("Hola desde Django 👋 (app creada con ayuda de Cursor)")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", index),
]
