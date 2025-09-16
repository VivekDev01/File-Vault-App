# from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse

def hello_files(request):
    return JsonResponse({
        "message": "Hello from the files app!",
        "status": "success"
    })
