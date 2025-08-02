import math

def main():
    ab_str = input("Enter the length of AB: ")
    ab = float(ab_str)
    ac_str = input("Enter the length of AC: ")
    ac = float(ac_str)
    sum_of_squares = (ab ** 2) + (ac ** 2)
    bc = math.sqrt(sum_of_squares)
    print(f"The length of BC (the hypotenuse) is: {bc}")

if __name__ == '__main__':
    main()