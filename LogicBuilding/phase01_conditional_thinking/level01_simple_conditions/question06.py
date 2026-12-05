def main():
    # question : Take two numbers and print the larger one.

    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))

    if num1 > num2:
        print(f"{num1} is greater than {num2}")
    elif num2 > num1:
        print(f"{num2} is greater than {num1}")
    else:
        print("Both numbers are equal")


if __name__ == "__main__":
    main()

"""
Explanation:
The variables `first`, and `second` hold the values that the logic checks, counts, or transforms.
The condition `first > second` decides whether the current value matches the requirement.
Only the branch whose condition becomes true prints its message.
"""