def greet(name):
    print(f"Greetings {name}!")

def main():
    user_name = input("What's your name? ")
    greet(user_name)

if __name__ == '__main__':
    main()