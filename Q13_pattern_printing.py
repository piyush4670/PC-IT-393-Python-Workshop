# Pattern 1
n1 = int(input("Enter rows for Pattern 1: "))

print("\nPattern 1:")
for i in range(1, n1 + 1):
    for j in range(1, 2 * n1):
        if j <= i or j >= 2 * n1 - i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


# Pattern 2
n2 = int(input("\nEnter rows for Pattern 2: "))

print("\nPattern 2:")
for i in range(1, 2 * n2):
    for j in range(1, 2 * n2):
        if abs(n2 - i) + abs(n2 - j) <= n2 - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
