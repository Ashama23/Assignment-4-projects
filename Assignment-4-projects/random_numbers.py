import random
NUM_RANDOM = 10
MIN_VALUE = 1
MAX_VALUE = 100

def main():
    for i in range(NUM_RANDOM):
        value = random.randint(MIN_VALUE, MAX_VALUE)
        print(str(value) + " ", end="")
    print()

if __name__ == '__main__':
    main()