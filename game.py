import random

print("Tossing a coin...")
results = []

for i in range(1, 4):
    side = random.choice(["Heads", "Tails"])
    results.append(side)
    print(f"Round {i}: {side}")

heads = results.count("Heads")
tails = results.count("Tails")
print(f"Heads: {heads}, Tails: {tails}")

# 勝敗判定を追加
if heads > tails:
    print("You won")
else:
    print("You lost")
