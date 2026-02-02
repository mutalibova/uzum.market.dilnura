from django.shortcuts import render
from .models import Narsalar

def home(request):
    narsalar = Narsalar.objects.all()
    return render(request, 'home.html', {'narsalar': narsalar})

def detail(request):
    narsalar = Narsalar.objects.all()    
    return render(request, 'detail.html', {'narsalar': narsalar})