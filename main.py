print("STUDENT MARKS ANALYZER")

print("----------------------")

name = input("Enter student name: ")

marks = []

for i in range(1, 6):

    mark = float(input(f"Enter subject {i} mark: "))

    marks.append(mark)

total = sum(marks)

average = total / len(marks)

if average >= 90:

    grade = "A"

elif average >= 75:

    grade = "B"

elif average >= 60:

    grade = "C"

elif average >= 50:

    grade = "D"

else:

    grade = "F"

result = "PASS" if all(m >= 35 for m in marks) else "FAIL"

print("\n--- STUDENT REPORT ---")

print("Name:", name)

print("Total Marks:", total)

print("Average:", average)

print("Grade:", grade)

print("Result:", result)
