# Write code below 💖

def welcome():
  print("Bienvenido al Autoservicio")
  print("1-🍔 Hamburguesa")
  print("2-🍟 Papas Fritas")
  print("3-🥤 Bebida")
  print("4-🍦 Helado")
  print("5-🍪 Galleta")

welcome()

options= int(input("elige una opción:"))

def get_order(option):
  if option == 1:
    print("Has elegido una Hamburguesa 🍔")
  elif option == 2:
    print("Has elegido Papas Fritas 🍟")
  elif option == 3:
    print("Has elegido una Bebida 🥤")
  elif option == 4:
    print("Has elegido un Helado 🍦")
  elif option == 5:
    print("Has elegido una Galleta 🍪")
  else:
    print("Opción no válida, por favor elige entre 1 y 5.")

get_order(options)