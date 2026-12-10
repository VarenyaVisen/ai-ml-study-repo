def main():
    # question : Take a person's age as input and check whether they are eligible to vote.
    age = int(input("Enter your age: "))

    if age>0:

        if 1 <= age < 18:
            print("Ineligible to vote")
        else:
            print("Eligible to vote")
    else:
        print("Invalid age")

if __name__ == "__main__":
    main()