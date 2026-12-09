'''
student = {
    "course" : "CSE",
    "completed_days" : 5
}

student["college"] = "IITGN"
student["course"] = "Computer Science"
student["completed_days"] = 6
student["year"] = 1

print(student.get("year", 1))

for key, value in student.items():
    print(key, ":", value)

print(student.keys())
print(student.values())
print("year" in student)
'''

marks = {
    "English" : 87,
    "Maths" : 84,
    "DIP" : 87
}

marks["EG"] = 84

for subject, score in marks.items():
    print(subject, ":", score)

avg = sum(marks.values())/len(marks)
print(avg)

removed_score = marks.pop("DIP")
print("Removed score:", removed_score)
print(marks)
