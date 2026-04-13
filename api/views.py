import json
import os
import time
from django.http import JsonResponse
from django.conf import settings

# Calculate the path to pokedex.json, which is in the base directory of the django project
POKEDEX_PATH = os.path.join(settings.BASE_DIR, 'pokedex.json')

def load_pokedex():
    with open(POKEDEX_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

def search_by_name(request, name):
    time.sleep(0.2) # 200ms delay
    pokedex = load_pokedex()
    for pokemon in pokedex:
        if pokemon['name'].get('english', '').lower() == name.lower():
            # Return single object, formatting the name to only have the English string
            res = pokemon.copy()
            res['name'] = pokemon['name'].get('english', '')
            return JsonResponse(res)
    return JsonResponse({'error': 'Pokemon not found'}, status=404)

def search_by_type(request, pokemon_type):
    time.sleep(0.3) # 300ms delay
    pokedex = load_pokedex()
    results = []
    for pokemon in pokedex:
        types = [t.lower() for t in pokemon.get('type', [])]
        if pokemon_type.lower() in types:
            results.append(pokemon)
    # Return an array list
    return JsonResponse(results, safe=False)

def search_by_attack(request, attack_value):
    time.sleep(0.5) # 500ms delay
    pokedex = load_pokedex()
    results = []
    try:
        attack_value = int(attack_value)
    except ValueError:
        return JsonResponse({'error': 'Invalid attack value'}, status=400)
        
    for pokemon in pokedex:
        if pokemon.get('base', {}).get('Attack') == attack_value:
            results.append(pokemon)
    # Return an array list
    return JsonResponse(results, safe=False)
