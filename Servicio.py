import requests
from random import randint
from Pokemon import *

def obtenerPokemon():
    pokemonRandom = randint(1,1000)
    url=f"https://pokeapi.co/api/v2/pokemon/{pokemonRandom}"
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        return respuesta.json()
    else:
        print("fallo la request perrito")


def crearPokemon(pokemonJson):
    nivel=randint(1,10)
    probabilidadCritico=randint(1,10)
    nombre=pokemonJson["name"]
    tipo=pokemonJson["types"][0]["type"]["name"]
    vida=pokemonJson["stats"][0]["base_stat"]
    ataque=pokemonJson["stats"][1]["base_stat"]
    defensa=pokemonJson["stats"][2]["base_stat"]
    if tipo == "fire":
        return TipoFuego(nombre,nivel,ataque,vida,defensa,probabilidadCritico)
    elif tipo == "grass":
        return TipoPlanta(nombre,nivel,ataque,vida,defensa,probabilidadCritico)
    elif tipo == "water":
        return TipoAgua(nombre,nivel,ataque,vida,defensa,probabilidadCritico)
    
    else:
        return TipoOtro(nombre,nivel,ataque,vida,defensa,probabilidadCritico)

    

