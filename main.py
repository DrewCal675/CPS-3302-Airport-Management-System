import tkinter
import tkinter.messagebox
import sqlite3

def main():
    def run_query(query, params=()):
        conn = sqlite3.connect('airport.db')
        cur = conn.cursor()
        cur.execute(query, params)
        conn.commit()
        results = cur.fetchall()
        conn.close()
        return results

    def add_plane():
        capacity = capacity_entry.get()
        run_query('INSERT INTO Plane (Capacity) VALUES (?)', (capacity,))
        tkinter.messagebox.showinfo('Success', 'Plane added successfully')
        capacity_entry.delete(0, tkinter.END)

    def add_passenger():
        first = first_entry.get()
        last = last_entry.get()
        run_query('INSERT INTO Passenger (FirstName, LastName) VALUES (?, ?)', (first, last))
        tkinter.messagebox.showinfo('Success', 'Passenger added successfully.')
        first_entry.delete(0, tkinter.END)
        last_entry.delete(0, tkinter.END)

    def add_flight():
        destination = dest_entry.get()
        time = time_entry.get()
        plane_id = flight_plane_entry.get()
        run_query('INSERT INTO Flight (Time, Destination, PlaneID) VALUES (?, ?, ?)',
                  (time, destination, plane_id))
        tkinter.messagebox.showinfo('Success', 'Flight added successfully.')
        dest_entry.delete(0, tkinter.END)
        time_entry.delete(0, tkinter.END)
        flight_plane_entry.delete(0, tkinter.END)

    def book_ticket():
        passenger_id = ticket_passenger_entry.get()
        flight_id = ticket_flight_entry.get()
        run_query('INSERT INTO Ticket (PassengerID, FlightID) VALUES (?, ?)',
                  (passenger_id, flight_id))
        tkinter.messagebox.showinfo('Success', 'Ticket booked successfully.')
        ticket_passenger_entry.delete(0, tkinter.END)
        ticket_flight_entry.delete(0, tkinter.END)

    def show_list(title, rows):
        popup = tkinter.Toplevel(main_window)
        popup.title(title)
        listbox = tkinter.Listbox(popup, width=60, height=12)
        listbox.pack(padx=10, pady=10)
        if len(rows) == 0:
            listbox.insert(tkinter.END, 'No records found.')
        else:
            for row in rows:
                line = ' '.join(str(item) for item in row)
                listbox.insert(tkinter.END, line)

    def view_planes():
        rows = run_query('SELECT PlaneID, Capacity FROM Plane')
        show_list('Planes (ID, Capacity)', rows)

    def view_passengers():
        rows = run_query('SELECT PassengerID, FIrstName, LastName FROM Passenger')
        show_list('Passengers (ID, First, Last)', rows)

    def view_flights():
        rows = run_query('SELECT FlightID, Destination, TIme, PlaneID FROM Flight')
        show_list('Flights (ID, Destination, Time, PlaneID)', rows)

    def view_tickets():
        rows = run_query('''SELECT Ticket.TicketID,
                                    Passenger.FirstName,
                                    Passenger.LastName,
                                    Flight.Destination,
                                    Flight.Time
                            FROM Ticket, Passenger, Flight
                            WHERE Ticket.PassengerID = Passenger.PassengerID
                            AND Ticket.FlightID = Flight.FlightID''')
        show_list('Tickets (ID, Passenger, Destination, Time)', rows)

    main_window = tkinter.Tk()
    main_window.title('Airport Management System')

    plane_frame = tkinter.Frame(main_window)
    tkinter.Label(plane_frame, text='Plane Capacity:').pack(side='left')
    capacity_entry = tkinter.Entry(plane_frame, width=10)
    capacity_entry.pack(side='left')
    tkinter.Button(plane_frame, text='Add Plane', command=add_plane).pack(side='left', padx=5)
    tkinter.Button(plane_frame, text='View Planes', command=view_planes).pack(side='left')
    plane_frame.pack(padx=10, pady=5, anchor='w')

    passenger_frame = tkinter.Frame(main_window)
    tkinter.Label(passenger_frame, text='First Name:').pack(side='left')
    first_entry = tkinter.Entry(passenger_frame, width=10)
    first_entry.pack(side='left')
    tkinter.Label(passenger_frame, text='Last Name:').pack(side='left')
    last_entry = tkinter.Entry(passenger_frame, width=10)
    last_entry.pack(side='left')
    tkinter.Button(passenger_frame, text='Add Passenger', command=add_passenger).pack(side='left', padx=5)
    tkinter.Button(passenger_frame, text='View Passengers', command=view_passengers).pack(side='left')
    passenger_frame.pack(padx=10, pady=5, anchor='w')

    flight_frame = tkinter.Frame(main_window)
    tkinter.Label(flight_frame, text='Destination:').pack(side='left')
    dest_entry = tkinter.Entry(flight_frame, width=10)
    dest_entry.pack(side='left')
    tkinter.Label(flight_frame, text='Time:').pack(side='left')
    time_entry = tkinter.Entry(flight_frame, width=14)
    time_entry.pack(side='left')
    tkinter.Label(flight_frame, text='PlaneID:').pack(side='left')
    flight_plane_entry = tkinter.Entry(flight_frame, width=5)
    flight_plane_entry.pack(side='left')
    tkinter.Button(flight_frame, text='Add Flight', command=add_flight).pack(side='left', padx=5)
    tkinter.Button(flight_frame, text='View Flights', command=view_flights).pack(side='left')
    flight_frame.pack(padx=10, pady=5, anchor='w')

    ticket_frame = tkinter.Frame(main_window)
    tkinter.Label(ticket_frame, text='PassengerID:').pack(side='left')
    ticket_passenger_entry = tkinter.Entry(ticket_frame, width=5)
    ticket_passenger_entry.pack(side='left')
    tkinter.Label(ticket_frame, text='FlightID:').pack(side='left')
    ticket_flight_entry = tkinter.Entry(ticket_frame, width=5)
    ticket_flight_entry.pack(side='left')
    tkinter.Button(ticket_frame, text='Book Ticket', command=book_ticket).pack(side='left', padx=5)
    tkinter.Button(ticket_frame, text='View Tickets', command=view_tickets).pack(side='left')
    ticket_frame.pack(padx=10, pady=5, anchor='w')

    tkinter.Button(main_window, text='Quit', command=main_window.destroy).pack(pady=10)

    tkinter.mainloop()

if __name__ == '__main__':
    main()