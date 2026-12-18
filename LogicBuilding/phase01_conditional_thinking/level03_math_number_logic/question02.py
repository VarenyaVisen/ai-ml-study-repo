def main():
    #question: Take a 3-digit number and determine if the middle digit is the largest, smallest, or neither.
    num = int(input("Enter a 3 digit number : "))

    ones = num//10
    middle = (num//10)%10
    hundreds = num//100

    if middle > ones and middle > hundreds:
        print("Middle digit is the largest")
    elif middle < ones and middle < hundreds:
        print("Middle digit is smallest")
    else:
        print("Middle digit is neither")

if __name__ == "__main__":
    main()