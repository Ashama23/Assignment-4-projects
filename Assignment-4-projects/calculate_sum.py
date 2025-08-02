def get_integer_input(prompt):
    while True:
        try:
            user_input = input(prompt)
            number = int(user_input)
            return number
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def main():
    first_number = get_integer_input("Enter the first number: ")
    second_number = get_integer_input("Enter the second number: ")
    total_sum = first_number + second_number
    print(f"\nThe sum of {first_number} and {second_number} is {total_sum}.")


if __name__ == '__main__':
    main()