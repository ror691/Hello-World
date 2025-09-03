# Write code below 💖

import random

items= ["🍒", "🍇", "🍉", "7️⃣"]

results= random.choices(items, k=3)

print(f"{results[0]} | {results[1]} | {results[2]}")

if all(symbol == "7️⃣" for symbol in results):
    print("¡Jackpot! 💰")
else:
    print("Thanks for playing!")
