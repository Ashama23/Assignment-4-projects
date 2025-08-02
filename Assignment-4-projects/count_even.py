def count_even(lst):
    while True:
        input_str = input("Enter an integer or press enter to stop: ")
        if input_str == "":
            break

        try:
            number = int(input_str)
            lst.append(number)
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    even_count = 0
    for number in lst:
        if number % 2 == 0:
            even_count += 1
    print(f"There are {even_count} even numbers in the list.")

def main():
    numbers_list = []
    count_even(numbers_list)

if __name__ == '__main__':
    main()