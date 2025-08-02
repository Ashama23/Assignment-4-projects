def main():
    phonebook = {
        "John": "555-1234",
        "Jane": "555-5678",
        "Joe": "555-9876"
    }

    print(f"John's phone number is: {phonebook['John']}")

    phonebook["Jill"] = "555-4321"
    print(f"Jill's phone number is: {phonebook['Jill']}")

    del phonebook["Joe"]
    print("Joe has been removed from the phonebook.")

    print("\nCurrent phonebook entries:")
    for name, number in phonebook.items():
        print(f"{name}: {number}")


if __name__ == '__main__':
    main()