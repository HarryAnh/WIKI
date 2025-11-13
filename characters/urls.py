from django.shortcuts import render
from .models import Character

def home(request):
    characters = Character.objects.all()
    return render(request, 'characters/home.html', {'characters': characters})
