def main():
    # question : Take two numbers as input and check whether one number is a multiple of the other.

    num1 = int(input("Enter a number 1 : "))
    num2 = int(input("Enter a number 2 : "))

    if num1 == 0 and num2 == 0:
        print("Both numbers are zero; divisibility is undefined.")
    elif num1 == 0 or num2 == 0:
        print("Zero cannot be a divisor.")
    elif num1%num2 == 0:
        print(f"{num1} is divisible by {num2}")
    elif num2%num1 == 0:
        print(f"{num2} is divisible by {num1}")
    else:
        print("They are not divisible by each other")

if __name__ == "__main__":
    main()

