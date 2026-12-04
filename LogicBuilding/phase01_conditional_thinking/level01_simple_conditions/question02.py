def main():
    # question : Check if a number is even or odd
    number = int(input("Enter a number: "))

    if number%2 == 0:
        print(f"The number {number} is EVEN")
    else:
        print(f"The number {number} is ODD")

if __name__ == "__main__":
    main()

"""
Explanation:
The value stored in `number` is the input that the conditions or loops work on.
The condition `number % 2 == 0` decides whether the current value matches the requirement.
Only the branch whose condition becomes true prints its message.
"""