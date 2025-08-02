def main():
    user_input_str = input("Enter a number: ")
    curr_value = int(user_input_str)
    while curr_value < 100:
        curr_value = curr_value * 2
        print(curr_value, end=" ")
    print()

if __name__ == '__main__':
    main()