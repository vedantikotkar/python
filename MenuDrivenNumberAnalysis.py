num = int(input("Enter a number: "))

while True:
    print("\n1. Prime Number")
    print("2. Palindrome")
    print("3. Armstrong")
    print("4. Factorial")
    print("5. Sum of Digits")
    print("6. Reverse Number")
    print("7. Exit")

    ch = input("Enter your choice: ")

    if ch == "1":
        count = 0
        for i in range(1, num + 1):
            if num % i == 0:
                count += 1

        if count == 2:
            print("Prime Number")
        else:
            print("Not Prime")

    elif ch == "2":
        if str(num) == str(num)[::-1]:
            print("Palindrome")
        else:
            print("Not Palindrome")

    elif ch == "3":
        s = str(num)
        total = 0
        for i in s:
            total += int(i) ** len(s)

        if total == num:
            print("Armstrong Number")
        else:
            print("Not Armstrong")

    elif ch == "4":
        fact = 1
        for i in range(1, num + 1):
            fact = fact * i
        print("Factorial:", fact)

    elif ch == "5":
        total = 0
        for i in str(num):
            total += int(i)
        print("Sum of digits:", total)

    elif ch == "6":
        print("Reverse:", str(num)[::-1])

    elif ch == "7":
        break

    elif ch == "":
        continue

    else:
        print("Invalid choice")
        pass