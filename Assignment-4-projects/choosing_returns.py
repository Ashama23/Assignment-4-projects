ADULT_AGE = 18

def is_adult(age):
    if age >= ADULT_AGE:
        return True
    else:
        return False

def main():
    age_str = input("How old is this person?: ")
    person_age = int(age_str)
    result = is_adult(person_age)
    print(result)

if __name__ == '__main__':
    main()