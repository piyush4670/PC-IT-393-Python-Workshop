# Program to check whether a character is a vowel or consonant

ch = input("Enter a character: ").lower()

if len(ch) == 1 and ch.isascii() and ch.isalpha():
    if ch in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Invalid input")
