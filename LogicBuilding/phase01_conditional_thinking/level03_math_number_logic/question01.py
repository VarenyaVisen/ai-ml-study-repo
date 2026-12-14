def main():

    # question : Take a 3-digit number and check if all digits are distinct.

    num = int(input("Enter a number: "))
    num_list = []

    while num > 0:
        last_digit = num%10
        num_list.append(last_digit)
        num = num //10

    count = 0
    for i in range(0,len(num_list) - 1):
        for j in range(i+1,len(num_list)):
            if num_list[i] == num_list[j]:
                count +=1

    if count > 0:
        print("Not distinct")
    else:
        print("Distinct")

if __name__ == "__main__":
    main()