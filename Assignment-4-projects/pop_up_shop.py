def main():
    fruit_prices = {
        'apple': 2.50,
        'durian': 15.00,
        'jackfruit': 20.00,
        'kiwi': 1.00,
        'rambutan': 5.50,
        'mango': 3.00
    }

    total_cost = 0.0

    for fruit in fruit_prices:
        quantity_str = input(f"How many ({fruit}) do you want?: ")
        quantity = int(quantity_str)
        cost = quantity * fruit_prices[fruit]
        total_cost += cost

    print(f"Your total is ${total_cost}")


if __name__ == '__main__':
    main()