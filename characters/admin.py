from django.contrib import admin
 
from .models import Character,Element,Character_Skil,Charskin,TypeElementPet,PetList,SkillPet

admin.site.register(Character)
admin.site.register(Element)
admin.site.register( Character_Skil)
admin.site.register( Charskin)
admin.site.register(TypeElementPet)
admin.site.register( PetList)
admin.site.register( SkillPet )

# Register your models here.
