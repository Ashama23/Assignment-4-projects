def main():
    AFFIRMATION = "I am capable of doing anything I put my mind to."

    prompt = f"Please type the following affirmation: {AFFIRMATION}"
    print(prompt)
    user_input = input()
    while user_input != AFFIRMATION:
        print("Hmmm That was not the affirmation.")
        print(prompt)
        user_input = input()

    print("That's right! :)")

if __name__ == '__main__':
    main()