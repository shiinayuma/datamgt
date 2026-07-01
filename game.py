import random


print("Who are you?")
name = input("> ")
print(f"Hello, {name}!")

print("Tossing a coin...")
results = []

for i in range(1, 4):
    side = random.choice(["Heads", "Tails"])
    results.append(side)
    print(f"Round {i}: {side}")

heads = results.count("Heads")
tails = results.count("Tails")
print(f"Heads: {heads}, Tails: {tails}")
