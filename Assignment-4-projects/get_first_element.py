def get_first_element(lst):
    first_element = lst[0]
    print(f"The first element is: {first_element}")


def main():
    user_list = []
    print("Enter elements for the list. Press enter on an empty line when you are done.")

    while True:
        element = input("Enter an element: ")
        if element == "":
            break  
        user_list.append(element)
    if user_list:
        get_first_element(user_list)
    else:
        print("You created an empty list!")

if __name__ == '__main__':
    main()