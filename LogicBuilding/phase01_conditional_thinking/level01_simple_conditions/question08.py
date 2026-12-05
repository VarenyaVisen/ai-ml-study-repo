def main():
    # question : Take a temperature as input and classify it:
    # Below 15°C → Cold
    # Between 15°C and 30°C (inclusive) → Warm
    # Above 30°C → Hot

    temp = float(input("Enter a temperature : "))

    if temp < 15:
        print("Cold")
    elif temp >= 15 and temp <= 30:
        print("Warm")
    else:
        print("Hot")

if __name__ == "__main__":
    main()

"""
Explanation:
The value stored in `temperature` is the input that the conditions or loops work on.
The if/else checks test the important cases in order: `temperature < 15`, `temperature <= 30`.
Only the branch whose condition becomes true prints its message.
"""