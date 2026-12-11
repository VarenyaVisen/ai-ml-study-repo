def main():
    # question : Take a number between 1 and 7 as input and print the corresponding day.
    
    num = int(input("Enter a number (1-7): "))

    match num:
        case 1:
            print("Monday")
        case 2:
            print("Tuesday")
        case 3:
            print("Wednesday")
        case 4:
            print("Thursday")
        case 5:
            print("Friday")
        case 6:
            print("Saturday")
        case 7:
            print("Sunday")
        case _:
            print("Invalid number")

if __name__ == "__main__":
    main()