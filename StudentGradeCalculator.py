name = input("Enter student name: ")
roll = input("Enter roll number: ")

m1 = int(input("Enter subject 1 marks: "))
m2 = int(input("Enter subject 2 marks: "))
m3 = int(input("Enter subject 3 marks: "))
m4 = int(input("Enter subject 4 marks: "))
m5 = int(input("Enter subject 5 marks: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

if percentage >= 75:
    grade = "O"
elif percentage >= 60:
    grade = "A"
elif percentage >= 50:
    grade = "B"
elif percentage >= 40:
    grade = "C"
else:
    grade = "F"

if m1 >= 35 and m2 >= 35 and m3 >= 35 and m4 >= 35 and m5 >= 35 and percentage >= 40:
    result = "PASS"
else:
    result = "FAIL"

print("\n--- Student Result ---")
print("Name:", name)
print("Roll Number:", roll)
print("Total:", total)
print("Percentage:", percentage)
print("Grade:", grade)
print("Result:", result)