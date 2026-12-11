def main():
    # question : Take two numbers as input and determine whether:
    #   1. Both numbers are even.
    #   2. Both numbers are odd.
    #   3. One is even and the other is odd.

    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))

    if num1%2 == 0 and num2%2 == 0:
        print("Both numbers are even")
    elif num1%2 == 0 or num2%2 == 0:
        print("One is even and the other is odd")
    else:
        print("Both are odd")

if __name__ == "__main__":
    main()