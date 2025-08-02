def in_range(n, low, high):
    return low <= n <= high

def main():
    print("Checking if 5 is between 1 and 10...")
    result1 = in_range(5, 1, 10)
    print(f"Result: {result1}")  
    print("-" * 20)

    print("Checking if -2 is between 0 and 100...")
    result2 = in_range(-2, 0, 100)
    print(f"Result: {result2}")  
    print("-" * 20)

    print("Checking if 20 is between 5 and 15...")
    result3 = in_range(20, 5, 15)
    print(f"Result: {result3}")  
    print("-" * 20)

    print("Checking if 1 is between 1 and 10...")
    result4 = in_range(1, 1, 10)
    print(f"Result: {result4}")  
    print("-" * 20)

    print("Checking if 10 is between 1 and 10...")
    result5 = in_range(10, 1, 10)
    print(f"Result: {result5}")  
    print("-" * 20)

if __name__ == '__main__':
    main()