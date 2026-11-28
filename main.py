import sqlite3

def main():
    conn = sqlite3.connect('airport.db')
    cur = conn.cursor()

    choice = '0'
    while choice != '9':
        print('\nAirport Management System')
        print('1. Add Plane')
        print('2. Add Passenger')
        print('3. Add Flight')
        print('4. Book Ticket')
        print('5. View Planes')
        print('6. View Passengers')
        print('7. View Flights')
        print('8. View Tickets')
        print('9. Exit')
        choice = input('Enter your choice: ')

        if choice == '1':
            capacity = input('Enter plane capacity: ')
            cur.execute('''INSERT INTO Plane (Capacity)
                           VALUES (?)''', (capacity,))
            conn.commit()
            print('Plane added successfully.')

        elif choice == '2':
            first_name = input('Enter first name: ')
            last_name = input('Enter last name: ')
            cur.execute('''INSERT INTO Passenger (FirstName, LastName)
                           VALUES (?, ?)''', (first_name, last_name))
            conn.commit()
            print('Passenger added successfully.')

        elif choice == '3':
            cur.execute('SELECT PlaneID, Capacity FROM Plane')
            planes = cur.fetchall()
            if len(planes) == 0:
                print('No planes exist yet. Add a plane first.')
            else:
                print('\nAvailable Planes:')
                for row in planes:
                    print(f'PlaneID {row[0]} (Capacity {row[1]})')
                destination = input('Enter destination: ')
                time = input('Enter departure time (e.g. 2027-05-10 14:30): ')
                plane_id = input('Enter the PlaneID for this flight: ')
                cur.execute('''INSERT INTO Flight (Time, Destination, PlaneID)
                               VALUES (?, ?, ?)''', (time, destination, plane_id))
                conn.commit()
                print('Flight added successfully.')

        elif choice == '4':
            print('(Book Ticket coming soon)')

        elif choice == '5':
            cur.execute('SELECT PlaneID, Capacity FROM Plane')
            results = cur.fetchall()
            print('\nPlaneID   Capacity')
            for row in results:
                print(f'{row[0]:<10}{row[1]}')

        elif choice == '6':
            cur.execute('SELECT PassengerID, FirstName, LastName FROM Passenger')
            results = cur.fetchall()
            print('\nID    First Name      Last Name')
            for row in results:
                print(f'{row[0]:<6}{row[1]:<16}{row[2]}')

        elif choice == '7':
            cur.execute('SELECT FlightID, Destination, Time, PlaneID FROM Flight')
            results = cur.fetchall()
            print('\nFlightID  Destination      Time               PlaneID')
            for row in results:
                print(f'{row[0]:<10}{row[1]:<17}{row[2]:<19}{row[3]}')

        elif choice == '8':
            print('(View Tickets coming soon)')

        elif choice == '9':
            print('Goodbye!')

        else:
            print('Invalid choice, try again.')

    conn.close()

if __name__ == '__main__':
    main()