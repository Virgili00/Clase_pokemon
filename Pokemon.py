from abc import ABC, abstractmethod
import time
from random import randint

class Pokemon(ABC):
    id_contador = 0

    def __init__(self,nombre,nivel,ataque_base,vida,defensa_base,probabilidad_critico):
        Pokemon.id_contador += 1

        self.id=Pokemon.id_contador
        self.nombre = nombre
        self.nivel = nivel
        self.ataque_base = ataque_base
        self.__vida = vida
        self.defensa_base = defensa_base
        self.probabilidad_critico = probabilidad_critico

    @abstractmethod
    def atacar(self):
        pass
    @abstractmethod
    def defender(self):
        pass

    def recibirDanio(self,danio):
        danio_final = danio-self.defensa_base
        self.__vida -= danio_final


    def pronunciar_nombre(self):
        while True:
            time.sleep(5000)
            print(self.nombre)

    def getVida(self):
        return self.__vida



class TipoFuego(Pokemon):

    def __init__(self,nombre,nivel,ataque_base,vida,defensa_base,probabilidad_critico):
        super().__init__(nombre,nivel,ataque_base+5,vida,defensa_base,probabilidad_critico)
    

    def atacar(self,pokemon:Pokemon):
        critico = randint(1,100)
        if critico < self.probabilidad_critico:
            print(f"{self.nombre}: ha lanzado un ataque critico de {self.ataque_base*1.5}")
            
            pokemon.recibirDanio(self.ataque_base * 1.5)
            
        else:
            print(f"{self.nombre}: ha lanzado un ataque basico de {self.ataque_base}")
            pokemon.recibirDanio(self.ataque_base)
            
    def defender(self):
        self.defensa_base += 5


class TipoPlanta(Pokemon):

    def __init__(self,nombre,nivel,ataque_base,vida,defensa_base,probabilidad_critico):
        super().__init__(nombre,nivel,ataque_base+5,vida,defensa_base,probabilidad_critico)
    

    def atacar(self,pokemon:Pokemon):
        critico = randint(1,100)
        if critico < self.probabilidad_critico:
            print(f"{self.nombre}: ha lanzado un ataque critico de {self.ataque_base*1.5}")
            
            pokemon.recibirDanio(self.ataque_base * 1.5)
            
        else:
            print(f"{self.nombre}: ha lanzado un ataque basico de {self.ataque_base}")
            pokemon.recibirDanio(self.ataque_base)
            
    def defender(self):
        self.defensa_base += 5


class TipoAgua(Pokemon):

    def __init__(self,nombre,nivel,ataque_base,vida,defensa_base,probabilidad_critico):
        super().__init__(nombre,nivel,ataque_base+5,vida,defensa_base,probabilidad_critico)
    

    def atacar(self,pokemon:Pokemon):
        critico = randint(1,100)
        if critico < self.probabilidad_critico:
            print(f"{self.nombre}: ha lanzado un ataque critico de {self.ataque_base*1.5}")
            
            pokemon.recibirDanio(self.ataque_base * 1.5)
            
        else:
            print(f"{self.nombre}: ha lanzado un ataque basico de {self.ataque_base}")
            pokemon.recibirDanio(self.ataque_base)
            
    def defender(self):
        self.defensa_base += 5

class TipoOtro(Pokemon):

    def __init__(self,nombre,nivel,ataque_base,vida,defensa_base,probabilidad_critico):
        super().__init__(nombre,nivel,ataque_base+5,vida,defensa_base,probabilidad_critico)
    

    def atacar(self,pokemon:Pokemon):
        critico = randint(1,100)
        if critico < self.probabilidad_critico:
            print(f"{self.nombre}: ha lanzado un ataque critico de {self.ataque_base*1.5}")
            
            pokemon.recibirDanio(self.ataque_base * 1.5)
            
        else:
            print(f"{self.nombre}: ha lanzado un ataque basico de {self.ataque_base}")
            pokemon.recibirDanio(self.ataque_base)
            
    def defender(self):
        self.defensa_base += 5


        