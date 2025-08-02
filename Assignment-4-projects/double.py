def double(num):
    return num * 2

def main():
    input_str = input("Enter a number: ")
    number = float(input_str)
    doubled_number = double(number)
    print(f"Double that is {doubled_number}")

if __name__ == '__main__':
    main()