MIN_HEIGHT = 50

def main():
    user_height_string = input("How tall are you? ")

    height = int(user_height_string)

    if height >= MIN_HEIGHT:
        print("You're tall enough to ride!")
    else:
        print("You're not tall enough to ride, but maybe next year!")


def tall_enough_extension():
    while True:
        user_height_string = input("How tall are you? ")
        if user_height_string == "":
            break
        height = int(user_height_string)

        if height >= MIN_HEIGHT:
            print("You're tall enough to ride!")
        else:
            print("You're not tall enough to ride, but maybe next year!")

def main():
    tall_enough_extension()

if __name__ == '__main__':
    main()