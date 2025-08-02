def main():
    PAKISTAN_VOTING_AGE = 18
    CHINA_VOTING_AGE = 25
    RUSSIA_VOTING_AGE = 48

    user_age_string = input("How old are you? ")

    age = int(user_age_string)

    if age >= PAKISTAN_VOTING_AGE:
        print(f"You can vote in Pakistan where the voting age is {PAKISTAN_VOTING_AGE}.")
    else:
        print(f"You cannot vote in Pakistan where the voting age is {PAKISTAN_VOTING_AGE}.")

    if age >= CHINA_VOTING_AGE:
        print(f"You can vote in China where the voting age is {CHINA_VOTING_AGE}.")
    else:
        print(f"You cannot vote in China where the voting age is {CHINA_VOTING_AGE}.")

    if age >= RUSSIA_VOTING_AGE:
        print(f"You can vote in Russia where the voting age is {RUSSIA_VOTING_AGE}.")
    else:
        print(f"You cannot vote in Russia where the voting age is {RUSSIA_VOTING_AGE}.")

if __name__ == '__main__':
    main()