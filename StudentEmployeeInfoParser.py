
import re

email_pattern = r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$"
mobile_pattern = r"^[6-9]\d{9}$"
url_pattern = r"^https?://([\w-]+\.)+[a-z]{2,}(/\S*)?$"
password_pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%!&]).{8,}$"
id_pattern = r"^MCA\d{2}CC\d{2}$"


def check(label, pattern, value):
    if re.fullmatch(pattern, value):
        print(label, "is Valid")
    else:
        print(label, "is Invalid")


print("Enter Student Details")

email = input("Email: ")
mobile = input("Mobile: ")
url = input("URL: ")
password = input("Password: ")
code = input("ID Code: ")

check("Email", email_pattern, email)
check("Mobile", mobile_pattern, mobile)
check("URL", url_pattern, url)
check("Password", password_pattern, password)
check("ID Code", id_pattern, code)


print("\nReading records from file")

pattern = re.compile(
    r"Name: (?P<name>[^,]+), Email: (?P<email>[^,]+), "
    r"Mobile: (?P<mobile>[^,]+), URL: (?P<url>[^,]+), "
    r"Password: (?P<pwd>[^,]+), ID: (?P<id>\S+)"
)

count = 0

with open("records.txt", "r") as file:
    for line in file:
        match = pattern.search(line)

        if match:
            data = match.groupdict()

            if (re.fullmatch(email_pattern, data["email"]) and
                re.fullmatch(mobile_pattern, data["mobile"]) and
                re.fullmatch(url_pattern, data["url"]) and
                re.fullmatch(password_pattern, data["pwd"]) and
                re.fullmatch(id_pattern, data["id"])):

                print("Valid:", data["name"])
                count += 1
            else:
                print("Invalid:", data["name"])

print("Total valid records:", count)
