import random

print("Tossing a coin...")
rounds = []

for i in range(1, 4):
    result = random.choice(["Heads", "Tails"])
    rounds.append(result)
    print(f"Round {i}: {result}")

heads_count = rounds.count("Heads")
tails_count = rounds.count("Tails")

print(f"Heads: {heads_count}, Tails: {tails_count}")
