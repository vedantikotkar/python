
from datetime import datetime
from pymongo import MongoClient, DESCENDING

try:
    client = MongoClient(
        "mongodb://localhost:27017/",
        serverSelectionTimeoutMS=3000
    )

    client.admin.command("ping")

    db = client["company"]
    employees = db["employees"]

    employees.delete_many({})

    data = [
        {"eid": 1, "name": "Amit", "dept": "IT",
         "salary": 55000, "doj": datetime(2022, 1, 10)},

        {"eid": 2, "name": "Sneha", "dept": "HR",
         "salary": 42000, "doj": datetime(2023, 3, 15)},

        {"eid": 3, "name": "Rahul", "dept": "Finance",
         "salary": 61000, "doj": datetime(2021, 7, 1)},

        {"eid": 4, "name": "Priya", "dept": "IT",
         "salary": 72000, "doj": datetime(2024, 2, 20)},

        {"eid": 5, "name": "Karan", "dept": "HR",
         "salary": 39000, "doj": datetime(2022, 11, 5)}
    ]

    employees.insert_many(data)

    print("\nEmployees in IT Department")

    for e in employees.find(
        {"dept": "IT"},
        {"_id": 0, "name": 1, "dept": 1}
    ):
        print(e)

    print("\nSalary Greater Than 50000")

    for e in employees.find(
        {"salary": {"$gt": 50000}},
        {"_id": 0, "name": 1, "salary": 1}
    ):
        print(e)

    print("\nEmployees Joined in 2022")

    for e in employees.find({
        "doj": {
            "$gte": datetime(2022, 1, 1),
            "$lte": datetime(2022, 12, 31)
        }
    }, {"_id": 0, "name": 1, "doj": 1}):
        print(e["name"], e["doj"].date())

    print("\nEmployees Sorted by Salary")

    for e in employees.find(
        {},
        {"_id": 0, "name": 1, "salary": 1}
    ).sort("salary", DESCENDING):
        print(e)

except Exception as e:
    print("Database Error:", e)

finally:
    if "client" in globals():
        client.close()
