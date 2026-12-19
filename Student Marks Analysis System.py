
# Student Marks Analysis System

print("=" * 45)
print("       STUDENT MARKS ANALYSIS SYSTEM")
print("=" * 45)


number_of_students = int(input("\nEnter number of students: "))

marks_list = []


for i in range(number_of_students):

    print(f"\nEnter marks for Student {i + 1}:")

    marks = float(input("Enter marks (0-100): "))

    
    while marks < 0 or marks > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        marks = float(input("Enter marks again: "))

    marks_list.append(marks)


total_marks = 0

for marks in marks_list:
    total_marks += marks

# Calculating average
average = total_marks / number_of_students


highest_marks = marks_list[0]
lowest_marks = marks_list[0]

for marks in marks_list:

    if marks > highest_marks:
        highest_marks = marks

    if marks < lowest_marks:
        lowest_marks = marks


passed_students = 0
failed_students = 0

for marks in marks_list:

    if marks >= 35:
        passed_students += 1
    else:
        failed_students += 1


print("\n" + "=" * 45)
print("             CLASS REPORT")
print("=" * 45)

for i in range(number_of_students):

    print(f"Student {i + 1}: {marks_list[i]} marks")

    if marks_list[i] >= 35:
        print("Result: PASS")
    else:
        print("Result: FAIL")


print("\n" + "-" * 45)
print("             CLASS ANALYSIS")
print("-" * 45)

print(f"Total Students : {number_of_students}")
print(f"Total Marks    : {total_marks}")
print(f"Average Marks  : {average:.2f}")
print(f"Highest Marks  : {highest_marks}")
print(f"Lowest Marks   : {lowest_marks}")
print(f"Passed         : {passed_students}")
print(f"Failed         : {failed_students}")

print("=" * 45)
print("       ANALYSIS COMPLETED SUCCESSFULLY")
print("=" * 45)
