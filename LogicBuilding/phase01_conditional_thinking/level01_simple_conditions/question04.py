def main():
    # question : Check if a number is divisible by both 3 and 5.

    number = int(input("Enter a number: "))

    if number%3 == 0 and number%5 == 0:
        print(f"The number {number} is divisible by both 3 and 5")
    elif number%3 == 0:
        print(f"The number {number} is divisible by 3")
    elif number%5 == 0:
        print(f"The number {number} is divisible by 5")
    else:
        print("The number is neither divisible by 5 nor 3")

if __name__ == "__main__":
    main()

"""
Explanation:
The value stored in `number` is the input that the conditions or loops work on.
The condition `number % 3 == 0 && number % 5 == 0` decides whether the current value matches the requirement.
Only the branch whose condition becomes true prints its message.
"""