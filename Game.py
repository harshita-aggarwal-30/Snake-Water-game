import random

# Computer chooses randomly
computer = random.choice([1, -1, 0])

youstr = input("Enter your choice (s for Snake, w for Water, g for Gun): ")

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

# Convert user input
you = youDict[youstr]

print(f"You chose {reverseDict[you]}")
print(f"Computer chose {reverseDict[computer]}")

# Game logic
if computer == you:
    print("DRAW!!")
elif (computer == -1 and you == 1):
    print("YOU WIN!!")
elif (computer == -1 and you == 0):
    print("YOU LOSE!!")
elif (computer == 1 and you == -1):
    print("YOU LOSE!!")
elif (computer == 1 and you == 0):
    print("YOU WIN!!")
elif (computer == 0 and you == 1):
    print("YOU LOSE!!")
elif (computer == 0 and you == -1):
    print("YOU WIN!!")
else:
    print("Invalid input")