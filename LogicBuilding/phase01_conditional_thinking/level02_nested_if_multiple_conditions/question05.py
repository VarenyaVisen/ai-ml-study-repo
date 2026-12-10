def main():
    # question : Time-Based Greeting Take an hour (0–23) as input 
    hour = int(input("Enter an hour (0-23) hr format : "))

    if hour >= 0 and hour <= 23:

        if hour >= 5 and hour <= 11:
            print("Good Morning!!")
        elif hour >= 12 and hour <=16:
            print("Good Afternoon!!")
        elif hour >= 17 and hour <= 20:
            print("Good Evening")
        else:
            print("Good Night!!")
    else:
        print("Please put an hour between 0-23 ")


if __name__ == "__main__":
    main()
