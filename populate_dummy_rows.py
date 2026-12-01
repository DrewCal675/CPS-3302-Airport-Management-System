import sqlite3

def main():
    conn = sqlite3.connect('airport.db')
    cur = conn.cursor()

    # Populate Plane (3 planes)
    planes = [
        ('Boeing 737', 180),
        ('Airbus A320', 150),
        ('Embraer E175', 76),
    ]
    cur.executemany('INSERT INTO Plane (Model, Capacity) VALUES (?, ?)', planes)

    # Populate Passenger (6 passengers)
    passengers = [
        ('Alice', 'Johnson'),
        ('Marcus', 'Owens'),
        ('Elena', 'Rostova'),
        ('David', 'Hall'),
        ('Sophia', 'Martinez'),
        ('Liam', 'OConnor'),
    ]
    cur.executemany('INSERT INTO Passenger (FirstName, LastName) VALUES (?, ?)', passengers)

    # Populate Flight (6 flights reusing 3 planes across multiple routes)
    flights = [
        ('2026-12-01 08:30', 'New York', 1),
        ('2026-12-01 14:15', 'Chicago', 2),
        ('2026-12-03 19:00', 'Miami', 1),
        ('2026-12-02 09:45', 'Boston', 3),
        ('2026-12-03 16:20', 'Los Angeles', 2),
        ('2026-12-04 11:10', 'Washington D.C.', 3),
    ]
    cur.executemany('INSERT INTO Flight (Time, Destination, PlaneID) VALUES (?, ?, ?)', flights)

    # Populate Ticket (10 tickets, with several passengers having multiple flights)
    tickets = [
        (1, 1),  # Alice -> JFK
        (1, 3),  # Alice -> MIA
        (2, 1),  # Marcus -> JFK
        (2, 5),  # Marcus -> LAX
        (3, 2),  # Elena -> ORD
        (3, 4),  # Elena -> BOS
        (3, 6),  # Elena -> DCA
        (4, 2),  # David -> ORD
        (5, 3),  # Sophia -> MIA
        (6, 5),  # Liam -> LAX
    ]
    cur.executemany('INSERT INTO Ticket (PassengerID, FlightID) VALUES (?, ?)', tickets)

    conn.commit()
    conn.close()
    print("Dummy rows populated successfully.")

if __name__ == '__main__':
    main()
