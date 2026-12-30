# Program to convert uppercase to lowercase
# and lowercase to uppercase

ch = input("Enter a character: ")

if len(ch) != 1 or not ch.isascii() or not ch.isalpha():
    print("Invalid input")
elif ch.isupper():
    print("Lowercase:", ch.lower())
else:
    print("Uppercase:", ch.upper())
