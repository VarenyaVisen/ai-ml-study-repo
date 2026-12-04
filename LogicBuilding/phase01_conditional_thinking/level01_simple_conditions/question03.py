def main():
    # questiion : Check if a number is divisible by 5.

    number = int(input("Enter a number: "))

    if number%5 == 0:
        print(f"The number {number} is divisible by 5")
    else:
        print(f"{number} is not divisible by 5")


if __name__ == "__main__":
    main()

"""
Explanation:
The value stored in `number` is the input that the conditions or loops work on.
The condition `number % 5 == 0` decides whether the current value matches the requirement.
Only the branch whose condition becomes true prints its message.
"""