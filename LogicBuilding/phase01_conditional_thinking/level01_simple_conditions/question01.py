def main():

    # Question 1: : Take a number and print whether it's positive, negative, or zero.

    number = int(input("Please enter a number: "))

    if number < 0:
        print(f"The number {number} is negative")
    elif number > 0:
        print(f"The number {number} is positive")
    else:
        print(f"The number {number} is zero")


if __name__ == "__main__":
    main()


"""
Explanation:
The value stored in `number` is the input that the conditions or loops work on.
The if/else checks test the important cases in order: `number > 0`, `number < 0`.
Only the branch whose condition becomes true prints its message.
"""