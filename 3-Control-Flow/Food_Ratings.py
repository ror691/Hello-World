# Write code below 💖
rating = float(input("Ingresa una calificación entre 0 y 5: "))

if rating > 5 or rating < 0:
    print("Por favor, ingresa una calificación válida entre 0 y 5.")
elif rating > 4.5:
    print("Extraordinary")
elif rating > 3.5:
    print("Excellent")
elif rating > 2.5:
    print("Good")
elif rating > 1.5:
    print("Fair")
else:
    print("Poor")