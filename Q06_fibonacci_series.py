# Program to print Fibonacci series up to n terms

n = int(input("Enter the number of terms: "))

if n <= 0:
    print("Please enter a positive number")
else:
    a = 0
    b = 1

    print("Fibonacci Series:")

    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c
