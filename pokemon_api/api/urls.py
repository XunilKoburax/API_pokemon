from django.urls import path
from . import views

urlpatterns = [
    path('pokemon/name/<str:name>/', views.search_by_name, name='search_by_name'),
    path('pokemon/type/<str:pokemon_type>/', views.search_by_type, name='search_by_type'),
    path('pokemon/attack/<int:attack_value>/', views.search_by_attack, name='search_by_attack'),
]
