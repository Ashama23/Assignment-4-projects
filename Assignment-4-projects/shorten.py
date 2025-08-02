MAX_LENGTH = 3

def shorten(lst):
    print("Shortening list...")
    while len(lst) > MAX_LENGTH:
        removed_item = lst.pop()
        print(f"Removed: {removed_item}")

def main():
    my_list = ['a', 'b', 'c', 'd', 'e', 'f']
    
    print(f"Original list: {my_list}")
    print(f"Original length: {len(my_list)}")
    print("-" * 20) 
    shorten(my_list)
    
    print("-" * 20)
    print(f"Final list: {my_list}")
    print(f"Final length: {len(my_list)}")

    print("\n--- Testing with a shorter list ---")
    short_list = [10, 20]
    print(f"Original list: {short_list}")
    shorten(short_list)
    print(f"Final list: {short_list}") 

if __name__ == '__main__':
    main()