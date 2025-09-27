import random

class Pokemon:
    def __init__(self, nombre=None):
        self.nombre = nombre
        self.maximoAtaque = random.randint(20, 100)
        self.vidaMaxima = random.randint(150, 400)
        self.vidaActual = self.vidaMaxima

    def recuperar(self):
        self.vidaActual = self.vidaMaxima

    def valorDeAtaque(self):
        return random.randint(0, self.maximoAtaque)


class Entrenador:
    def __init__(self, nombre=None, pokemon=None):
        self.nombre = nombre
        self.pokemon = pokemon

    def crearEntrenadorPokemon(self, num):
        nomEntrenador = input(f"Ingrese el nombre del entrenador {num}: ")
        nomPokemon = input("Ingrese el nombre del Pokémon: ")
        pokemon = Pokemon(nomPokemon)
        self.nombre = nomEntrenador
        self.pokemon = pokemon

        print("\n--- Entrenador y Pokémon creados ---")
        print(f"Entrenador: {self.nombre}")
        print(f"Pokémon: {self.pokemon.nombre}")
        print(f"Ataque máximo: {self.pokemon.maximoAtaque}")
        print(f"Vida máxima: {self.pokemon.vidaMaxima}")
        print(f"Vida actual: {self.pokemon.vidaActual}")
        print("------------------------------------\n")


def defender(quienRecibe, ataque, entrenador1, entrenador2):
    if quienRecibe == 1:
        entrenador1.pokemon.vidaActual -= ataque
        if entrenador1.pokemon.vidaActual < 0:
            entrenador1.pokemon.vidaActual = 0
        return entrenador1.pokemon.vidaActual
    elif quienRecibe == 2:
        entrenador2.pokemon.vidaActual -= ataque
        if entrenador2.pokemon.vidaActual < 0:
            entrenador2.pokemon.vidaActual = 0
        return entrenador2.pokemon.vidaActual


def Menu():
    print("Pelea Pokémon")
    jugador = Entrenador()
    jugador.crearEntrenadorPokemon(1)

    ganadas = 0
    perdidas = 0

    while True:
        print("Menú de Pelea")
        print("Presione 'P' para pelear")
        print("Presione 'F' para finalizar el juego")
        opcion = input("Seleccione una opción: ")

        if opcion.upper() == "P":
            rival = Entrenador()
            rival.crearEntrenadorPokemon(2)

            jugador.pokemon.recuperar()

            print("¡Comienza la batalla!")
            turno = 1

            while jugador.pokemon.vidaActual > 0 and rival.pokemon.vidaActual > 0:
                if turno == 1:
                    ataque = jugador.pokemon.valorDeAtaque()
                    print(f"{jugador.pokemon.nombre} ataca con {ataque}")
                    defender(2, ataque, jugador, rival)
                    print(f"Vida de {rival.pokemon.nombre}: {rival.pokemon.vidaActual}")
                    if rival.pokemon.vidaActual <= 0:
                        break
                    turno = 2
                
                else:
                    ataque = rival.pokemon.valorDeAtaque()
                    print(f"{rival.pokemon.nombre} ataca con {ataque}")
                    defender(1, ataque, jugador, rival)
                    print(f"Vida de {jugador.pokemon.nombre}: {jugador.pokemon.vidaActual}")
                    if rival.pokemon.vidaActual <= 0:
                        break
                    turno = 1

            if jugador.pokemon.vidaActual > 0:
                print(f"\nGanador: {jugador.nombre} con {jugador.pokemon.nombre}\n")
                ganadas += 1
            else:
                print(f"\nGanador: {rival.nombre} con {rival.pokemon.nombre}\n")
                perdidas += 1

        elif opcion.upper() == "F":
            print("\n--- Fin del juego ---")
            print(f"Entrenador: {jugador.nombre}")
            print(f"Pokémon: {jugador.pokemon.nombre}")
            print(f"Ataque máximo: {jugador.pokemon.maximoAtaque}")
            print(f"Vida máxima: {jugador.pokemon.vidaMaxima}")
            print(f"Encuentros ganados: {ganadas}")
            print(f"Encuentros perdidos: {perdidas}")
            break
        else:
            print("Opción inválida.")


Menu()