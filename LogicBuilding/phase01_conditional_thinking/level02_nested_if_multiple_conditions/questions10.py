def main():
    # question : Take a month number (1–12) as input and print the number of days in that month.

    num = int(input("Enter a number: "))

    match num:
        case 1 | 3 | 5 | 7 | 8 | 10 | 12:
            print("31 days")
        case 4 | 6 | 9 | 11:
            print("30 days")
        case 2:
            print("28 days")
        case _:
            print("Invalid month")

if __name__ == "__main__":
    main()