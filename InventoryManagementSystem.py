
from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError

client = MongoClient("mongodb://localhost:27017/")
db = client["shop"]
inventory = db["inventory"]

inventory.create_index("pid", unique=True)


def add_product():
    try:
        product = {
            "pid": int(input("Product ID: ")),
            "name": input("Product Name: "),
            "category": input("Category: "),
            "quantity": int(input("Quantity: ")),
            "price": float(input("Price: "))
        }

        inventory.insert_one(product)
        print("Product added")

    except DuplicateKeyError:
        print("Product ID already exists")


def update_product():
    pid = int(input("Product ID: "))
    price = float(input("New Price: "))

    result = inventory.update_one(
        {"pid": pid},
        {"$set": {"price": price}}
    )

    print("Updated" if result.matched_count else "Product not found")


def delete_product():
    pid = int(input("Product ID: "))

    result = inventory.delete_one({"pid": pid})

    print("Deleted" if result.deleted_count else "Product not found")


def search_product():
    name = input("Enter product name: ")

    result = inventory.find({
        "name": {"$regex": name, "$options": "i"}
    })

    for p in result:
        print(p)


def sell_stock():
    pid = int(input("Product ID: "))
    qty = int(input("Quantity to sell: "))

    result = inventory.update_one(
        {"pid": pid, "quantity": {"$gte": qty}},
        {"$inc": {"quantity": -qty}}
    )

    if result.modified_count:
        print("Stock updated")
    else:
        print("Product not found or insufficient stock")


def display_products():
    for p in inventory.find().sort("pid", 1):
        print(p)

    print("Total Products:", inventory.count_documents({}))


while True:
    print("\n1.Add Product")
    print("2.Update Price")
    print("3.Delete Product")
    print("4.Search Product")
    print("5.Sell Stock")
    print("6.Display Products")
    print("7.Exit")

    ch = input("Enter choice: ")

    try:
        if ch == "1":
            add_product()

        elif ch == "2":
            update_product()

        elif ch == "3":
            delete_product()

        elif ch == "4":
            search_product()

        elif ch == "5":
            sell_stock()

        elif ch == "6":
            display_products()

        elif ch == "7":
            break

        else:
            print("Invalid choice")

    except Exception as e:
        print("Error:", e)

client.close()



#mkdir inventory_project
#cd inventory_project
#python -m pip install pymongo
#New-Item inventory.py