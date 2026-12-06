def main():

    # question : Take a single character as input and classify it:
    # Uppercase letter → Uppercase
    # Lowercase letter → Lowercase
    # Digit → Digit
    # Anything else → Special Character

    char = input("Enter a character: ")

    if char.isupper():
        print("Uppercase")

    elif char.islower():
        print("Lowercase")

    elif char.isdigit():
        print("Digit")

    else:
        print("Special Character")


if __name__ == "__main__":
    main()


"""
Explanation:
The value stored in `ch` is the input that the conditions or loops work on.
The if/else checks test the important cases in order: `Character.isUpperCase(ch)`, `Character.isLowerCase(ch)`, `Character.isDigit(ch)`.
Only the branch whose condition becomes true prints its message.
"""