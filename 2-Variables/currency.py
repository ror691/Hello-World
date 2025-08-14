#Conversor de divisas

Pesos= int(input("what do you have left in pesos?"))

Soles= int(input("what do you have left in soles?"))

Reales= int(input("what do you have left in reales?"))

# Conversión a dólares

dolar_a_Pesos= Pesos / 4097

dolar_a_Soles= Soles / 3.57

dolar_a_Reales= Reales / 5.51

Total_dolares = dolar_a_Pesos + dolar_a_Soles + dolar_a_Reales

print("Total in dollars:", Total_dolares)