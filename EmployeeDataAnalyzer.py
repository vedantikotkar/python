employees = [
    {"name": "Amit", "dept": "IT", "salary": 55000},
    {"name": "Sneha", "dept": "HR", "salary": 42000},
    {"name": "Rahul", "dept": "Finance", "salary": 61000},
    {"name": "Priya", "dept": "IT", "salary": 72000}
]

# List
names = []

for e in employees:
    names.append(e["name"])

print("Employee Names:", names)

# Tuple
record = ("Amit", "IT", 55000)
print("Employee Tuple:", record)

# Dictionary
print("Employee Details:", employees[0])

# Search Employee
name = input("Enter employee name to search: ")

found = False

for e in employees:
    if e["name"].lower() == name.lower():
        print("Employee Found:", e)
        found = True

if not found:
    print("Employee Not Found")

# Highest Salary
highest = max(employees, key=lambda x: x["salary"])
print("Highest Salary:", highest)

# Unique Departments
departments = set()

for e in employees:
    departments.add(e["dept"])

print("Departments:", departments)

# Average Salary
total = 0

for e in employees:
    total += e["salary"]

average = total / len(employees)

print("Average Salary:", average)

# Salary Above Average
for e in employees:
    if e["salary"] > average:
        print("Above Average:", e["name"])