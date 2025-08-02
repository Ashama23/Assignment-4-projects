def main():
    dividend_str = input("Please enter an integer to be divided: ")
    dividend = int(dividend_str)
    divisor_str = input("Please enter an integer to divide by: ")
    divisor = int(divisor_str)
    result = dividend // divisor
    remainder = dividend % divisor
    print(f"The result of this division is {result} with a remainder of {remainder}")

if __name__ == '__main__':
    main()