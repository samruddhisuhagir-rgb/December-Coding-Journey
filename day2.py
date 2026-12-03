name = input("Enter your name: ")
marks = int(input("Enter your marks (0-100): "))

print("\n---STUDENT'S REPORT---")
print(f"Name: {name}")
print(f"Marks: {marks}")

if marks > 100 or marks < 0:
    grade = "Invalid marks! Enter a value between 0 and 100"
elif marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 40:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")
print("Passed", marks >= 40)
print("Distinction", marks >= 75)
print("Eligible for scholarship", marks >= 90 and marks <= 100)