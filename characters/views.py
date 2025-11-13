from django.shortcuts import render, get_object_or_404
from .models import Character,PetList 

# Trang chủ
def main_home(request):
    return render(request, 'characters/main_home.html')

# Trang danh sách nhân vật
def home(request):
    characters = Character.objects.all()
    return render(request, 'characters/home.html', {'characters': characters})

# Trang chi tiết một nhân vật
def character_detail(request, character_id):
    character = get_object_or_404(Character, id=character_id)
    skins = character.charskins.all()
    skills = character.skills.all().first()
 # Thêm dòng này

    return render(request, 'characters/character_detail.html', {
        'character': character,
        'skins': skins,
        'skills': skills,  # Truyền thêm
    })

def PetLists(request):
    pokemons = PetList.objects.all()
    return render(request, 'characters/pokemon_list.html', {'pokemons': pokemons})

def PetLists_detail(request, PetList_id):
    pokemons = get_object_or_404(PetList , id=PetList_id)
   
    return render(request, 'characters/pokemon_list.html', {'pokemons': pokemons})