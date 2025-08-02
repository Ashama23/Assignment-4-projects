import random
def roll_two_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    print(f"Die 1: {die1}")
    print(f"Die 2: {die2}")

def main():
    for i in range(3):
        print(f"Roll {i + 1}:")
        roll_two_dice()
        print()

if __name__ == '__main__':
    main()