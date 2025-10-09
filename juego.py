from Entrenador import *
from Pokemon import * 
from Batalla import *
from Servicio import *

class Juego:
    def __init__(self):
        self.salir = False
    
    def iniciarJuego(self):
        print("bienvenido a PokeMon")
        nombre_entrenador = input("Ingresa tu nombre")
        entrenador=Entrenador(nombre_entrenador)
        pokemon_inicial=self.elegirPokemonInicial()
        entrenador.capturar_pokemon(pokemon_inicial)
        
        while not self.salir:
            pokeSalvaje=self.generarPokemon()
            Batalla(entrenador,pokeSalvaje).iniciar_batalla()
            salida=int(input("desea salir del juego?"))
            if salida == 2:
                self.salir = True
            
             
            
    @staticmethod
    def elegirPokemonInicial():
        print("1-Charmander")
        print("2-Squirtle")
        print("3-Bulbasaur")
        while True:
            
            eleccion = int(input("elegi tu pokemon:"))
            

            if eleccion == 1:
                return TipoFuego("Charmander",5,100,100,10,10)
            elif eleccion == 2:
                return TipoAgua("Squirtle",5,100,100,10,10)
            elif eleccion == 3:
                return TipoPlanta("Bulbasaur",5,100,100,10,10)
            else:
                print("eleccion incorrecta intente de nuevo")

    def generarPokemon(self)->Pokemon:
        pokemonJson=obtenerPokemon()
        return crearPokemon(pokemonJson)
    

Juego().iniciarJuego()





