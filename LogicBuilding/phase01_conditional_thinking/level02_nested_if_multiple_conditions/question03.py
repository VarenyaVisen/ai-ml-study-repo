def valid_marks(num):

    if num >= 0 and num <= 100:
        return True


def main():

    # question : Take marks (0–100) as input and print the corresponding grade:
    """
    Marks	Grade
    90–100	A
    80–89	B
    70–79	C
    60–69	D
    Below 60	F
    """

    marks = int(input("Enter your marks: "))

    if valid_marks(marks):

        if marks >= 90 and marks <= 100:
            print("A")
        elif marks >= 80 and marks <= 89:
            print("B")
        elif marks >= 70 and marks <= 79:
            print("C")
        elif marks >= 60 and marks <= 69:
            print("D")
        else:
            print("F")

    else:
        print("Invalid marks")


if __name__ == "__main__":
    main()