from django.shortcuts import render
from app.models import Notes

def home(request):
    return render(request, 'index.html')