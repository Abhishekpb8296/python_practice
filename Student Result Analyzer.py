# Student Result Analyzer

name = input("Enter student name: ")

m1 = int(input("Enter marks in Math: "))
m2 = int(input("Enter marks in Science: "))
m3 = int(input("Enter marks in English: "))

total = m1 + m2 + m3
average = total / 3

if average >= 85:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "D"

if m1 >= 35 and m2 >= 35 and m3 >= 35:
    result = "PASS"
else:
    result = "FAIL"

print("\n--- Student Result ---")
print("Name:", name)
print("Total Marks:", total)
print("Average:", round(average, 2))
print("Grade:", grade)
print("Result:", result)
