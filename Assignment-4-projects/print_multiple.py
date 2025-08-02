def print_multiple(message, repeats):
    for i in range(repeats):
        print(message)

def main():
    message = input("Please type a message: ")
    repeats_str = input("Enter a number of times to repeat your message: ")
    repeats = int(repeats_str)
    print_multiple(message, repeats)

if __name__ == '__main__':
    main()