def main():
    # question : Take an alphabet character as input and check whether it belongs to:
    alphabet = input("Enter an alphabet: ").lower()

    if len(alphabet) == 1:
        if alphabet.isalpha():
            if 'a' <= alphabet <='m':
                print("First half of alphabet")
            else:
                print("Second half of alphabet")
        else:
            print("Invalid input, Please enter alphabet no characters")

    else:
        print("Please enter one alphabet only")


if __name__ == "__main__":
    main()