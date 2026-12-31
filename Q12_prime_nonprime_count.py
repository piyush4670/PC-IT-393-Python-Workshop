prime_count = 0
non_prime_count = 0

while True:
    num = int(input("Enter a number (-1 to stop): "))

    if num == -1:
        break

    if num <= 1:
        non_prime_count += 1
    else:
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            prime_count += 1
        else:
            non_prime_count += 1

print("Total Prime Numbers:", prime_count)
print("Total Non-Prime Numbers:", non_prime_count)
