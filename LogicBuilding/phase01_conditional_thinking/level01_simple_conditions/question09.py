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

"""
Explanation:
The value stored in `ch` is the input that the conditions or loops work on.
The helper checks characters against `a`, `e`, `i`, `o`, and `u`, so the main loop only needs to use that true/false result.
The if/else checks test the important cases in order: `Character.isLetter(ch)`, `isVowel(ch)`.
Only the branch whose condition becomes true prints its message.
"""