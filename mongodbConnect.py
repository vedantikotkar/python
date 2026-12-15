
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["college"]
students = db["students"]


def insert_student():
    student = {
        "student_id": int(input("Student ID: ")),
        "name": input("Name: "),
        "course": input("Course: "),
        "semester": int(input("Semester: ")),
        "marks": float(input("Marks: ")),
        "mobile": input("Mobile: "),
        "email": input("Email: ")
    }

    students.insert_one(student)
    print("Student inserted")


def display_students():
    for s in students.find({}, {"_id": 0}):
        print(s)


def search_student():
    sid = int(input("Enter Student ID: "))

    s = students.find_one(
        {"student_id": sid},
        {"_id": 0}
    )

    print(s if s else "Student not found")


def update_student():
    sid = int(input("Enter Student ID: "))
    marks = float(input("Enter new marks: "))

    result = students.update_one(
        {"student_id": sid},
        {"$set": {"marks": marks}}
    )

    if result.matched_count:
        print("Student updated")
    else:
        print("Student not found")


def delete_student():
    sid = int(input("Enter Student ID: "))

    result = students.delete_one({"student_id": sid})

    if result.deleted_count:
        print("Student deleted")
    else:
        print("Student not found")


while True:
    print("\n1.Insert 2.Display 3.Search")
    print("4.Update 5.Delete 6.Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        insert_student()

    elif ch == "2":
        display_students()

    elif ch == "3":
        search_student()

    elif ch == "4":
        update_student()

    elif ch == "5":
        delete_student()

    elif ch == "6":
        break

    else:
        print("Invalid choice")

client.close()
