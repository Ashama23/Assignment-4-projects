def main():
    """
    This program prints the terms of the Fibonacci sequence.

    It starts with the first term, 0, and continues to generate and
    print subsequent terms as long as they are less than a defined
    maximum value.
    """
    # A constant to define the upper limit for the Fibonacci terms.
    MAX_TERM_VALUE = 10000

    # Initialize the first two terms of the Fibonacci sequence.
    # 'a' will represent the current term, and 'b' will be the next.
    a, b = 0, 1

    # Loop as long as the current term 'a' is less than the maximum value.
    while a < MAX_TERM_VALUE:
        # Print the current term. The 'end=" "' part ensures that
        # subsequent numbers are printed on the same line, separated by a space.
        print(a, end=" ")
        
        # Calculate the next term by updating 'a' and 'b'.
        # The new 'a' becomes the old 'b'.
        # The new 'b' becomes the sum of the old 'a' and old 'b'.
        a, b = b, a + b
    
    # Print a newline character at the end for clean formatting in the terminal.
    print()


# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()