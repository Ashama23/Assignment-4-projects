def main():
    counts = {}
    while True:
        num_str = input("Enter a number: ")
        if num_str == "":
            break
        try:
            number = int(num_str)
            counts[number] = counts.get(number, 0) + 1
        except ValueError:
            print("Invalid input. Please enter a number.")

    for num, count in counts.items():
        if count == 1:
            print(f"{num} appears 1 time.")
        else:
            print(f"{num} appears {count} times.")

if __name__ == '__main__':
    main()