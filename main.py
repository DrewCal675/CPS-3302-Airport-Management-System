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
            print('(Add Flight coming soon)')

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
            print('(View Flights coming soon)')

        elif choice == '8':
            print('(View Tickets coming soon)')

        elif choice == '9':
            print('Goodbye!')

        else:
            print('Invalid choice, try again.')

    conn.close()

if __name__ == '__main__':
    main()