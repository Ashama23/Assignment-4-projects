def main():
    INCHES_PER_FOOT = 12
    feet_str = input("Enter number of feet: ")
    feet = float(feet_str)
    inches = feet * INCHES_PER_FOOT
    print(f"{feet} feet is equal to {inches} inches.")

if __name__ == '__main__':
    main()