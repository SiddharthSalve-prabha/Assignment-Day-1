#Create a student result management program using lists and conditions.
#Requirements:
#Store student marks
#Calculate average
#Display grade
#Show highest marks

marks = [78, 85, 92, 67, 88]

average = sum(marks) / len(marks)
highest = max(marks)

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "Fail"

print("Average =", average)
print("Grade =", grade)
print("Highest Marks =", highest)