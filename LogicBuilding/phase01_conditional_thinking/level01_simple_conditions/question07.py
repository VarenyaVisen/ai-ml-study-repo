def main():
    # question : Take three numbers and print the largest.

    num1 = int(input("Enter number 1 : "))
    num2 = int(input("Enter number 2 : "))
    num3 = int(input("Enter number 3 : "))

    largest = num1

    if num2 > largest:
        largest = num2

    if num3 > largest:
        largest = num3

    print(f"Largest number is : {largest}")

if __name__ == "__main__":
    main()

"""
Explanation:
The variables `first`, and `largest` hold the values that the logic checks, counts, or transforms.
The if/else checks test the important cases in order: `second > largest`, `third > largest`.
Only the branch whose condition becomes true prints its message.
"""