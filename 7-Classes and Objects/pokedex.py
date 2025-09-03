# Write code below 💖

class Pokemon:
    def __init__(self, entry, name, types, description, is_caught):
        self.entry = entry
        self.name = name
        self.types = types
        self.description = description
        self.is_caught = is_caught

    def speak(self):
        print(f"{self.name} {self.name}")

    def display_details(self):
        print(f"Entry Number: {self.entry}")
        print(f"Name: {self.name}")
        print(f"Type: {', '.join(self.types)}")
        print(f"Description: {self.description}")
        if self.is_caught:
            print(f"{self.name} has already been caught!\n")
        else:
            print(f"{self.name} has not been caught yet.\n")

# Crear objetos Pokémon
Pikachu = Pokemon(25, "Pikachu", ["Electrico"],
    "Cuando se enfada este Pokémon descarga la energía que almacena en el interior de las bolsas de las mejillas", True)

Charmander = Pokemon(4, "Charmander", ["Fuego"],
    "Prefiere las cosas calientes. Dicen que si llueve le cae agua fría por la cabeza, se debilita.", False)

Squirtle = Pokemon(7, "Squirtle", ["Agua"],
    "Cuando retrae su largo cuello en el caparazón, dispara agua a una presión increíble.", True)

# Llamadas a métodos
Pikachu.speak()
Pikachu.display_details()

Charmander.speak()
Charmander.display_details()

Squirtle.speak()
Squirtle.display_details()
