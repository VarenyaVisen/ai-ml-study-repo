def is_vowel(ch):

    char = ch.lower()
    return char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u'


def main():
    # question : Take a single alphabet character as input.
    # If it's a, e, i, o, u → print Vowel
    # Otherwise → print Consonant

    alpha = input("Enter an alphabet : ")

    if alpha.isalpha():
        if is_vowel(alpha):
            print("Vowel")
        else:
            print("Consonant")
    else:
        print("Not an alphabet")
      

if __name__ == "__main__":
    main()