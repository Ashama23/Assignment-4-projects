def add_three_copies(a_list, data_to_add):
    for i in range(3):
        a_list.append(data_to_add)

def main():
    message = input("Enter a message to copy: ")

    my_list = []
    print(f"List before: {my_list}")
    add_three_copies(my_list, message)
    print(f"List after: {my_list}")

if __name__ == '__main__':
    main()