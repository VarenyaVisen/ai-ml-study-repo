def main():
    # question : Check if a given year is a leap year.
    """
    A year is a leap year if:
        1. It is divisible by 400, OR
        2. It is divisible by 4 AND NOT divisible by 100.
    """

    year = int(input("Enter a year : "))

    if (year%400 == 0) or (year%4 == 0 and year%100 != 0):
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")

if __name__ == "__main__":
    main()

"""
Explanation:
The value stored in `year` is the input that the conditions or loops work on.
The condition `(year % 400 == 0) || (year % 4 == 0 && year % 100 != 0)` decides whether the current value matches the requirement.
Only the branch whose condition becomes true prints its message.
"""