def main():
    # Take three sides of a triangle as input and check whether they form a valid triangle.
    """
    Hint: A triangle is valid if the sum of any two sides is greater than the third side.

    For sides a, b, and c, you need to check all three conditions:
        1. (a+b>c)
        2. (a+c>b)
        3. (b+c>a)
    """
    a = int(input("Enter side 1: "))
    b = int(input("Enter side 2: "))
    c = int(input("Enter side 3: "))

    if (a + b) > c and (a + c) > b and (b + c) > a:
        print("Valid triangle")
    else:
        print("Invalid triangle")


if __name__ == "__main__":
    main()

"""
Explanation:
The value stored in `a` is the input that the conditions or loops work on.
The condition `a + b > c && a + c > b && b + c > a` decides whether the current value matches the requirement.
Only the branch whose condition becomes true prints its message.
"""