def print_divisors(num):
    for i in range(1, num + 1):
        if num % i == 0:
            print(i)

def main():
    input_str = input("Enter a number: ")
    number = int(input_str)
    print(f"Here are the divisors of {number}")
    print_divisors(number)

if __name__ == '__main__':
    main()