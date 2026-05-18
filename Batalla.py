from Pokemon import *
from Entrenador import * 
from random import randint
class Batalla:
    def __init__(self,entrenador:Entrenador,pokemon_salvaje:Pokemon):
        self.entrenador = entrenador
        self.pokemon_salvaje = pokemon_salvaje
        self.turno = True

    
    #True = Entrenador
    #False = pokemon_salvaje
    def definirTurno(self,pokemon:Pokemon):
        if pokemon.velocidad >= self.pokemon_salvaje.velocidad:
            self.turno = True
        else:
            self.turno = False
        

    def iniciar_batalla(self):
        print(f"te encontraste un {self.pokemon_salvaje.nombre} salvaje")
        pokemonEntrenador=self.entrenador.elegir_pokemon()


        self.mostrarStatsBatalla(pokemonEntrenador)

        while pokemonEntrenador.estaVivo() and self.pokemon_salvaje.estaVivo():
            if self.turno:
                self.turno_entrenador(pokemonEntrenador)
                self.turno = not self.turno
            else:
                self.turno_salvaje(pokemonEntrenador)
                self.turno = not self.turno
            self.mostrarStatsBatalla(pokemonEntrenador)
        if pokemonEntrenador.estaVivo():
            pokemonEntrenador.maxearStats()
            self.pokemon_salvaje.maxearStats()
            
            self.entrenador.capturar_pokemon(self.pokemon_salvaje)
            
            print(f"Ganaste, ya capturaste {self.pokemon_salvaje.nombre}")
            
        else:
            pokemonEntrenador.maxearStats()
            print("Perdiste Wachin")

        

    def turno_entrenador(self,pokemon:Pokemon):
        while True:
            print("elegí una accion")
            print("1-atacar")
            print("2-defender")
            accion=int(input())
            if accion == 1:
                pokemon.atacar(self.pokemon_salvaje)
                break
            elif accion == 2:
                pokemon.defender()
                break
            else:
                print("le pifiaste maestro")

    def turno_salvaje(self,pokemon:Pokemon):
        accion = randint(0,1)

        if accion == 0:
            self.pokemon_salvaje.atacar(pokemon)          
        elif accion == 1:
            self.pokemon_salvaje.defender()
                
    def mostrarStatsBatalla(self,pokemon:Pokemon):
        print("Stats de la batalla")
        print(f"Stats de pokemon {self.pokemon_salvaje.nombre}")
        self.pokemon_salvaje.stats()
        print(f"stats de {pokemon.nombre}")
        pokemon.stats()


        






            



        