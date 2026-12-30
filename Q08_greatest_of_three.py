# Program to find greatest of three numbers
# Without using logical AND

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

# Method 1: Using if-else

if a >= b:
    if a >= c:
        greatest = a
    else:
        greatest = c
else:
    if b >= c:
        greatest = b
    else:
        greatest = c

print("Greatest using if-else:", greatest)

# Method 2: Using ternary operator

greatest = (a if a >= c else c) if a >= b else (b if b >= c else c)

print("Greatest using ternary:", greatest)
