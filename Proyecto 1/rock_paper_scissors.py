#juego piedra, papel o tijera

import random

print("¡Bienvenido al juego de Rock, Paper, Scissors, lizard o spock!")

while True:
              
computer = random.randint(1,5)


print('+------------------------+')
print('|rock=1 🪨                |')
print('|paper=2 📄              |')
print('|scissors=3 ✂️            |')
print('|lizard=4  🦎            |')
print('|spock=5  🖖             |')
print('+------------------------+')

player= int(input("Elige: 1,2,3,4 o 5:"))

rock=1
paper=2
scissors=3
lizard=4
spock=5

if player == 1 and computer == 1:
    print("Empate, ambos eligieron piedra.")
elif player == 1 and computer == 2:
    print("Perdiste, la computadora eligió papel.")
elif player == 1 and computer == 3:
    print("Ganaste, la computadora eligió tijera.")
elif player == 1 and computer == 4:
    print("Ganaste, la computadora eligió lagarto.")
elif player == 1 and computer == 5: 
    print("Perdiste, la computadora eligió spock.")
elif player == 2 and computer == 1: 
    print("Ganaste, la computadora eligió piedra.")
elif player == 2 and computer == 2:
    print("Empate, ambos eligieron papel.")
elif player == 2 and computer == 3:
    print("Perdiste, la computadora eligió tijera.")
elif player == 2 and computer == 4:
    print("Perdiste, la computadora eligió lagarto.")
elif player == 2 and computer == 5:
    print("Ganaste, la computadora eligió spock.")
elif player == 3 and computer == 1:
    print("Perdiste, la computadora eligió piedra.")
elif player == 3 and computer == 2:
    print("Ganaste, la computadora eligió papel.")
elif player == 3 and computer == 3:
    print("Empate, ambos eligieron tijera.")
elif player == 3 and computer == 4:
    print("Ganaste, la computadora eligió lagarto.")
elif player == 3 and computer == 5:
    print("Perdiste, la computadora eligió spock.")
elif player == 4 and computer == 1:
    print("Perdiste, la computadora eligió piedra.")
elif player == 4 and computer == 2:
    print("Ganaste, la computadora eligió papel.")
elif player == 4 and computer == 3:
    print("Perdiste, la computadora eligió tijera.")
elif player == 4 and computer == 4:
    print("Empate, ambos eligieron lagarto.")
elif player == 4 and computer == 5:
    print("Ganaste, la computadora eligió spock.")
elif player == 5 and computer == 1:
    print("Ganaste, la computadora eligió piedra.")
elif player == 5 and computer == 2:
    print("Perdiste, la computadora eligió papel.")
elif player == 5 and computer == 3:
    print("Ganaste, la computadora eligió tijera.")
elif player == 5 and computer == 4:
    print("Perdiste, la computadora eligió lagarto.")
elif player == 5 and computer == 5:
    print("Empate, ambos eligieron spock.")
else:
    print("Opción no válida, por favor elige entre Piedra, Papel, Tijera, Lagarto o Spock.")
