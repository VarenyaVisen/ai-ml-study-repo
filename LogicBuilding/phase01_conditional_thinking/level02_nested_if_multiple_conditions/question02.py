def valid_triangle(a,b,c):
    if (a+b) > c and (a+c) > b and (b+c) > a:
        return True

def main():

    # question : If the sides form a valid triangle, determine whether it is equilateral, isosceles, or scalene.

    a = int(input("Enter side 1 : "))
    b = int(input("Enter side 2 : "))
    c = int(input("Enter side 3 : "))

    if valid_triangle(a,b,c):

        if a == b == c:
            print("Equilateral")
        elif a == b or b == c or c == a:
            print("Isosceles")
        else:
            print("Scalene")
    else:
        print("Invalid Triangle")


if __name__ == "__main__":
    main()


"""
Explanation:
The value stored in `a` is the input that the conditions or loops work on.
The if/else checks test the important cases in order: `a + b > c && a + c > b && b + c > a`, `a == b && b == c`, `a == b || b == c || a == c`.
Only the branch whose condition becomes true prints its message.
"""