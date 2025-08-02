def average(num1, num2):
    return (num1 + num2) / 2

def main():
    number1 = 10
    number2 = 20
    result = average(number1, number2)
    print(f"The average of {number1} and {number2} is: {result}")

    number3 = 5.5
    number4 = 10.5
    result2 = average(number3, number4)
    print(f"The average of {number3} and {number4} is: {result2}")

if __name__ == '__main__':
    main()