from django.db import models

class Character(models.Model):
    name = models.CharField(max_length=100)
    constellation = models.CharField(max_length=100, null=True, blank=True)
    vision = models.ForeignKey('Element', on_delete=models.SET_NULL, null=True, blank=True, related_name='characters')
    weapon_type = models.CharField(max_length=50, null=True, blank=True)
    rarity = models.IntegerField(choices=[(4, '4-star'), (5, '5-star')], null=True, blank=True)
    region = models.CharField(max_length=50, null=True, blank=True)
    birthday = models.CharField(max_length=10, null=True, blank=True)
    title = models.CharField(max_length=100, null=True, blank=True)
    affiliation = models.CharField(max_length=100, null=True, blank=True)
    about = models.TextField(null=True, blank=True)
    special_dish = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='characters/', null=True, blank=True)

    
    

    # Kỹ năng
    

    # Chỉ số
    strength = models.IntegerField(null=True, blank=True)
    agility = models.IntegerField(null=True, blank=True)
    intelligence = models.IntegerField(null=True, blank=True)
    hp = models.FloatField(null=True, blank=True)
    defense = models.FloatField(null=True, blank=True)
    attack = models.FloatField(null=True, blank=True)
    crit_rate = models.FloatField(null=True, blank=True)
    crit_dmg = models.FloatField(null=True, blank=True)
    damage_bonus = models.FloatField(null=True, blank=True)

    # Cung mệnh
    constellation_detail = models.TextField(null=True, blank=True)
    constellation_1 = models.TextField(null=True, blank=True)
    constellation_2 = models.TextField(null=True, blank=True)
    constellation_3 = models.TextField(null=True, blank=True)
    constellation_4 = models.TextField(null=True, blank=True)
    constellation_5 = models.TextField(null=True, blank=True)
    constellation_6 = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

class Character_Skil(models.Model):
    character = models.ForeignKey(Character, on_delete=models.CASCADE, related_name='skills')

    # Normal Attack
    name_normal_attack = models.CharField(max_length=50,null=True, blank=True)
    description_normal_attack = models.TextField(null=True, blank=True)
    image_normal_attack = models.ImageField(upload_to='skill/', null=True, blank=True)

    # Elemental Skill
    name_elemental_skill = models.CharField(max_length=50,null=True, blank=True)
    description_elemental_skill = models.TextField(null=True, blank=True)
    image_elemental_skill = models.ImageField(upload_to='skill/', null=True, blank=True)

    # Elemental Burst
    name_elemental_burst = models.CharField(max_length=50,null=True, blank=True)
    description_elemental_burst = models.TextField(null=True, blank=True)
    image_elemental_burst = models.ImageField(upload_to='skill/', null=True, blank=True)

    # Passive Skill 1
    name_passive_skill_1 = models.CharField(max_length=50,null=True, blank=True)
    description_passive_skill_1 = models.TextField(null=True, blank=True)
    image_passive_skill_1 = models.ImageField(upload_to='skill/', null=True, blank=True)

    # Passive Skill 2
    name_passive_skill_2 = models.CharField(max_length=50,null=True, blank=True)
    description_passive_skill_2 = models.TextField(null=True, blank=True)
    image_passive_skill_2 = models.ImageField(upload_to='skill/', null=True, blank=True)

    # Exploration Skill (không có tên & ảnh)
    description_exploration_skill = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Kỹ năng của {self.character.name}"
 

class Element(models.Model):  # sửa tên Elenment => Element
    name = models.CharField(max_length=50)  # thêm name để __str__ không lỗi
    image_element = models.ImageField(upload_to='element/', null=True, blank=True)

    def __str__(self):
        return self.name
    
class Charskin(models.Model):
    character = models.ForeignKey(Character, on_delete=models.CASCADE, related_name='charskins')
    image_skin = models.ImageField(upload_to='characters/skin', null=True, blank=True)  # Sửa ở đây
    name_skin = models.CharField(max_length=100,null=True, blank=True)

    def __str__(self):
        return f"Skin {self.name_skin} của {self.character.name}"


# -------------------------------------pet-------------------------------------------

# Bảng 2: Thông tin các hệ
class TypeElementPet(models.Model):
    name = models.CharField(max_length=50, unique=True)
    image_eelement = models.ImageField(upload_to='pet/imgae_Element')
    def __str__(self):
        return self.name

# Bảng 1: Thông tin Pokemon
class PetList(models.Model):
    name = models.CharField(max_length=100)
    avatar = models.ImageField(upload_to='pet/imgae_avatars/')
    image = models.ImageField(upload_to='pet/imgae_Pet/')
    description = models.TextField(blank=True)
   # Một Pokemon có thể có nhiều hệ

    def __str__(self):
        return self.name

# Bảng 3: Thông tin skill (sắp theo hệ)
class SkillPet(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    power = models.IntegerField(null=True, blank=True)
    skill_type = models.ForeignKey(TypeElementPet, on_delete=models.CASCADE, related_name='skills')

    def __str__(self):
        return self.name