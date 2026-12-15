
import threading

seats = {
    1: None,
    2: None,
    3: None,
    4: None,
    5: None
}

lock = threading.Lock()


def book_ticket(user, seat):
    with lock:
        if seat not in seats:
            print(user, "- Invalid seat number")

        elif seats[seat] is None:
            seats[seat] = user
            print(user, "- Seat", seat, "Booked")

        else:
            print(user, "- Seat", seat, "Already booked")


requests = [
    ("User1", 1),
    ("User2", 1),
    ("User3", 2),
    ("User4", 3),
    ("User5", 3),
    ("User6", 5),
    ("User7", 2),
    ("User8", 4)
]

threads = []

for user, seat in requests:
    t = threading.Thread(
        target=book_ticket,
        args=(user, seat)
    )
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("\nFinal Seat Status")

for seat, user in seats.items():
    print("Seat", seat, ":", user if user else "Available")
