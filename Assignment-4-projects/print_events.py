def main():
    count = 0
    number = 0
    while count < 20:
        if number % 2 == 0:
            print(number, end=" ")
            count += 1
        number += 1
    print() 
    
if __name__ == '__main__':
    main()