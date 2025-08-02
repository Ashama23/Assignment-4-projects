def main():
    num_str = input("Type a number to see its square: ")
    number = float(num_str)
    square = number * number
    print(f"{number} squared is {square}")

if __name__ == '__main__':
    main()