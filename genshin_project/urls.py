"""
URL configuration for genshin_project project.

The `urlpatterns` list routes URLs to views. For more information see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path
from characters import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Trang chủ
    path('', views.main_home, name='mainhome'),

    # Danh sách nhân vật
    path('characters/', views.home, name='character_archive'),

    # Chi tiết nhân vật
    path('character/<int:character_id>/', views.character_detail, name='character_detail'),
    path('Pet/', views.PetLists, name='pet_list'),
    path('Pet/<int:PetList_id>/', views.PetLists_detail, name='PetLists_detail'),
]

# Phục vụ file media trong môi trường phát triển
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
