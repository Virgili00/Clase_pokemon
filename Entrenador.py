from Pokemon import *
class Entrenador:
    def __init__(self,nombre,pokemons:list = []):
        self.nombre = nombre
        self.pokemons = pokemons
        
    
    def capturar_pokemon(self,pokemon:Pokemon):
        self.pokemons.append(pokemon)

    def elegir_pokemon(self)->Pokemon:
        print(f"{self.nombre} che elegí el pokemon")
        while True:
            for pokemon in self.pokemons:
                print(f"{pokemon.id}-{pokemon.nombre}:nivel={pokemon.nivel}")
            pokemon_id = int(input("Elegi tu pokemon por id "))
            if pokemon_id in map(lambda a:a.id,self.pokemons):
                pokemon =  filter(lambda p: p.id == pokemon_id,self.pokemons)
                
                return next(pokemon)
            else:
                print("Le pifiaste flaco")




