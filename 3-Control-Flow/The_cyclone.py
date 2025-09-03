# Solicitar datos al usuario
Altura = int(input("Introduce tu altura en cm: "))
creditos = int(input("Introduce la cantidad de créditos: "))

# Verificar condiciones para ingresar a la montaña rusa
if Altura >= 137 and creditos >= 10:
    print("Puedes ingresar a la montaña rusa.")

elif Altura >= 137 and creditos < 10:
    print("No puedes ingresar a la montaña rusa, necesitas más créditos.")

elif Altura < 137 and creditos >= 10:
    print("No puedes ingresar a la montaña rusa, necesitas más altura.")

else:
    print("No puedes ingresar a la montaña rusa, necesitas más altura y más créditos.")