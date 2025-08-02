def num_in_stock(fruit):
    inventory = {
        'apple': 50,
        'banana': 75,
        'pear': 1000,
        'orange': 120,
        'grape': 200
    }
    return inventory.get(fruit, 0)

def main():
    fruit_to_check = input("Enter a fruit: ")
    stock_level = num_in_stock(fruit_to_check)
    
    if stock_level > 0:
        print("This fruit is in stock! Here is how many:")
        print(stock_level)
    else:
        print("This fruit is not in stock.")

if __name__ == '__main__':
    main()