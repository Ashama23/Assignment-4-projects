import random

def main():
    secret_number = random.randint(0, 99)
    
    print("I am thinking of a number between 0 and 99...")

    while True:
        guess_str = input("Enter a guess: ")
        try:
            guess = int(guess_str)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess > secret_number:
            print("Your guess is too high")
        elif guess < secret_number:
            print("Your guess is too low")
        else:
            print(f"Congrats! The number was: {secret_number}")
            break

if __name__ == '__main__':
    main()