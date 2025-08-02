def get_last_element(lst):
    last_element = lst[-1]
    print(f"The last element is: {last_element}")


def main():
    list_1 = [10, 20, 30, 40, 50]
    print(f"The list is: {list_1}")
    get_last_element(list_1)

    print("-" * 20) 
    list_2 = ["apple", "banana", "cherry"]
    print(f"The list is: {list_2}")
    get_last_element(list_2)

if __name__ == '__main__':
    main()