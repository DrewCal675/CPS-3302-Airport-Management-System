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

    # ----- PLANE -----
    def add_plane():
        run_query('INSERT INTO Plane (Capacity, Model) VALUES (?, ?)', (capacity_entry.get(), model_entry.get()))
        tkinter.messagebox.showinfo('Success', 'Plane added.')
        model_entry.delete(0, tkinter.END)
        capacity_entry.delete(0, tkinter.END)

    def update_plane():
        run_query('UPDATE Plane SET Capacity = ?, Model = ? WHERE PlaneID = ?',
                  (capacity_entry.get(), model_entry.get(), plane_id_entry.get()))
        tkinter.messagebox.showinfo('Success', 'Plane updated.')

    def delete_plane():
        run_query('DELETE FROM Plane WHERE PlaneID = ?', (plane_id_entry.get(),))
        tkinter.messagebox.showinfo('Success', 'Plane deleted.')

    def view_planes():
        show_list('Planes (ID, Model, Capacity)', run_query('SELECT PlaneID, Model, Capacity FROM Plane'))

    # ----- PASSENGER -----
    def add_passenger():
        run_query('INSERT INTO Passenger (FirstName, LastName) VALUES (?, ?)',
                  (first_entry.get(), last_entry.get()))
        tkinter.messagebox.showinfo('Success', 'Passenger added.')
        first_entry.delete(0, tkinter.END)
        last_entry.delete(0, tkinter.END)

    def update_passenger():
        run_query('UPDATE Passenger SET FirstName = ?, LastName = ? WHERE PassengerID = ?',
                  (first_entry.get(), last_entry.get(), passenger_id_entry.get()))
        tkinter.messagebox.showinfo('Success', 'Passenger updated.')

    def delete_passenger():
        run_query('DELETE FROM Passenger WHERE PassengerID = ?', (passenger_id_entry.get(),))
        tkinter.messagebox.showinfo('Success', 'Passenger deleted.')

    def view_passengers():
        show_list('Passengers (ID, First, Last)',
                  run_query('SELECT PassengerID, FirstName, LastName FROM Passenger'))

    # ----- FLIGHT -----
    def add_flight():
        run_query('INSERT INTO Flight (Time, Destination, PlaneID) VALUES (?, ?, ?)',
                  (time_entry.get(), dest_entry.get(), flight_plane_entry.get()))
        tkinter.messagebox.showinfo('Success', 'Flight added.')
        dest_entry.delete(0, tkinter.END)
        time_entry.delete(0, tkinter.END)
        flight_plane_entry.delete(0, tkinter.END)

    def update_flight():
        run_query('UPDATE Flight SET Destination = ?, Time = ?, PlaneID = ? WHERE FlightID = ?',
                  (dest_entry.get(), time_entry.get(), flight_plane_entry.get(), flight_id_entry.get()))
        tkinter.messagebox.showinfo('Success', 'Flight updated.')

    def delete_flight():
        run_query('DELETE FROM Flight WHERE FlightID = ?', (flight_id_entry.get(),))
        tkinter.messagebox.showinfo('Success', 'Flight deleted.')

    def view_flights():
        show_list('Flights (ID, Destination, Time, PlaneID)',
                  run_query('SELECT FlightID, Destination, Time, PlaneID FROM Flight'))

    # ----- TICKET -----
    def book_ticket():
        run_query('INSERT INTO Ticket (PassengerID, FlightID) VALUES (?, ?)',
                  (ticket_passenger_entry.get(), ticket_flight_entry.get()))
        tkinter.messagebox.showinfo('Success', 'Ticket booked.')
        ticket_passenger_entry.delete(0, tkinter.END)
        ticket_flight_entry.delete(0, tkinter.END)

    def update_ticket():
        run_query('UPDATE Ticket SET PassengerID = ?, FlightID = ? WHERE TicketID = ?',
                  (ticket_passenger_entry.get(), ticket_flight_entry.get(), ticket_id_entry.get()))
        tkinter.messagebox.showinfo('Success', 'Ticket updated.')

    def delete_ticket():
        run_query('DELETE FROM Ticket WHERE TicketID = ?', (ticket_id_entry.get(),))
        tkinter.messagebox.showinfo('Success', 'Ticket deleted.')

    def view_tickets():
        show_list('Tickets (ID, Passenger, Destination, Time)',
                  run_query('''SELECT Ticket.TicketID, Passenger.FirstName, Passenger.LastName,
                                      Flight.Destination, Flight.Time
                               FROM Ticket, Passenger, Flight
                               WHERE Ticket.PassengerID = Passenger.PassengerID
                               AND Ticket.FlightID = Flight.FlightID'''))

    # ----- shared popup list -----
    def show_list(title, rows):
        popup = tkinter.Toplevel(main_window)
        popup.title(title)
        listbox = tkinter.Listbox(popup, width=60, height=12)
        listbox.pack(padx=10, pady=10)
        if len(rows) == 0:
            listbox.insert(tkinter.END, 'No records found.')
        else:
            for row in rows:
                listbox.insert(tkinter.END, '   '.join(str(item) for item in row))

    # ----- window -----
    main_window = tkinter.Tk()
    main_window.title('Airport Management System')
    main_window.geometry('1000x400')
    main_window.configure(padx=15, pady=15, bg='#f0f4f8')

    title = tkinter.Label(main_window, text='Airport Management System',
                          font=('Arial', 18, 'bold'), bg='#f0f4f8', fg='#1e2761')
    title.pack(pady=(0, 15))

    # Plane row
    pf = tkinter.Frame(main_window)
    tkinter.Label(pf, text='Model:').pack(side='left')
    model_entry = tkinter.Entry(pf, width=8); model_entry.pack(side='left')
    tkinter.Label(pf, text='Capacity:').pack(side='left')
    capacity_entry = tkinter.Entry(pf, width=8); capacity_entry.pack(side='left')
    tkinter.Label(pf, text='PlaneID:').pack(side='left')
    plane_id_entry = tkinter.Entry(pf, width=5); plane_id_entry.pack(side='left')
    tkinter.Button(pf, text='Add', command=add_plane).pack(side='left', padx=2)
    tkinter.Button(pf, text='Update', command=update_plane).pack(side='left', padx=2)
    tkinter.Button(pf, text='Delete', command=delete_plane).pack(side='left', padx=2)
    tkinter.Button(pf, text='View Planes', command=view_planes).pack(side='left', padx=2)
    pf.pack(padx=10, pady=5, anchor='w')

    # Passenger row
    paf = tkinter.Frame(main_window)
    tkinter.Label(paf, text='First:').pack(side='left')
    first_entry = tkinter.Entry(paf, width=8); first_entry.pack(side='left')
    tkinter.Label(paf, text='Last:').pack(side='left')
    last_entry = tkinter.Entry(paf, width=8); last_entry.pack(side='left')
    tkinter.Label(paf, text='PassengerID:').pack(side='left')
    passenger_id_entry = tkinter.Entry(paf, width=5); passenger_id_entry.pack(side='left')
    tkinter.Button(paf, text='Add', command=add_passenger).pack(side='left', padx=2)
    tkinter.Button(paf, text='Update', command=update_passenger).pack(side='left', padx=2)
    tkinter.Button(paf, text='Delete', command=delete_passenger).pack(side='left', padx=2)
    tkinter.Button(paf, text='View Passengers', command=view_passengers).pack(side='left', padx=2)
    paf.pack(padx=10, pady=5, anchor='w')

    # Flight row
    ff = tkinter.Frame(main_window)
    tkinter.Label(ff, text='Dest:').pack(side='left')
    dest_entry = tkinter.Entry(ff, width=8); dest_entry.pack(side='left')
    tkinter.Label(ff, text='Time:').pack(side='left')
    time_entry = tkinter.Entry(ff, width=12); time_entry.pack(side='left')
    tkinter.Label(ff, text='PlaneID:').pack(side='left')
    flight_plane_entry = tkinter.Entry(ff, width=5); flight_plane_entry.pack(side='left')
    tkinter.Label(ff, text='FlightID:').pack(side='left')
    flight_id_entry = tkinter.Entry(ff, width=5); flight_id_entry.pack(side='left')
    tkinter.Button(ff, text='Add', command=add_flight).pack(side='left', padx=2)
    tkinter.Button(ff, text='Update', command=update_flight).pack(side='left', padx=2)
    tkinter.Button(ff, text='Delete', command=delete_flight).pack(side='left', padx=2)
    tkinter.Button(ff, text='View Flights', command=view_flights).pack(side='left', padx=2)
    ff.pack(padx=10, pady=5, anchor='w')

    # Ticket row
    tf = tkinter.Frame(main_window)
    tkinter.Label(tf, text='PassengerID:').pack(side='left')
    ticket_passenger_entry = tkinter.Entry(tf, width=5); ticket_passenger_entry.pack(side='left')
    tkinter.Label(tf, text='FlightID:').pack(side='left')
    ticket_flight_entry = tkinter.Entry(tf, width=5); ticket_flight_entry.pack(side='left')
    tkinter.Label(tf, text='TicketID:').pack(side='left')
    ticket_id_entry = tkinter.Entry(tf, width=5); ticket_id_entry.pack(side='left')
    tkinter.Button(tf, text='Book', command=book_ticket).pack(side='left', padx=2)
    tkinter.Button(tf, text='Update', command=update_ticket).pack(side='left', padx=2)
    tkinter.Button(tf, text='Delete', command=delete_ticket).pack(side='left', padx=2)
    tkinter.Button(tf, text='View Tickets', command=view_tickets).pack(side='left', padx=2)
    tf.pack(padx=10, pady=5, anchor='w')

    tkinter.Button(main_window, text='Quit', command=main_window.destroy).pack(pady=10)

    tkinter.mainloop()

if __name__ == '__main__':
    main()