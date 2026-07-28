import random

print("===== Probability Basics =====\n")

# Coin Toss Simulation
tosses = 1000
heads = 0

for _ in range(tosses):
    if random.choice(["H", "T"]) == "H":
        heads += 1

tails = tosses - heads

print(f"Total Tosses : {tosses}")
print(f"Heads        : {heads}")
print(f"Tails        : {tails}")

print("\nProbability of Heads:")
print(round(heads / tosses, 2))

print("\nProbability of Tails:")
print(round(tails / tosses, 2))

# Dice Roll Simulation
rolls = 1000
six_count = 0

for _ in range(rolls):
    if random.randint(1, 6) == 6:
        six_count += 1

print("\nDice Roll Probability")

print("Probability of Getting 6:")
print(round(six_count / rolls, 2))