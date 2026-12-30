# Program to check voting eligibility

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")
elif age >= 18:
    print("Eligible to vote")
else:
    years = 18 - age
    print("Not eligible to vote")
    print("Years to wait:", years)
