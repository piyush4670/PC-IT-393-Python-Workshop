n = int(input("Enter number of students: "))

marks = []

for i in range(n):
    mark = float(input("Enter marks: "))
    marks.append(mark)

highest = max(marks)
lowest = min(marks)
average = sum(marks) / n

print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", average)
