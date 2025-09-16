from django.urls import path
from .views import hello_files

urlpatterns = [
    path('hello/', hello_files),
]
