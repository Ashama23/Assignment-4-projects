def double_list_elements(numbers):
    doubled_list = []
    for number in numbers:
        doubled_list.append(number * 2)
    return doubled_list

def main():
    numbers = [1, 2, 3, 4]
    print(f"Original list: {numbers}")
    doubled_numbers = double_list_elements(numbers)
    print(f"List after doubling: {doubled_numbers}")

if __name__ == '__main__':
    main()