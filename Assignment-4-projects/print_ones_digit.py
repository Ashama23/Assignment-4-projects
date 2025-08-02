def print_ones_digit(num):
    ones_digit = num % 10
    print(f"The ones digit is {ones_digit}")

def main():
    input_str = input("Enter a number: ")
    number = int(input_str)
    print_ones_digit(number)

if __name__ == '__main__':
    main()