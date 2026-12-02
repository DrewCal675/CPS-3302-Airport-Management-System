import tkinter
import tkinter.messagebox
import sqlite3

# ----- colors -----
BG = '#eef2f7'       # window background
CARD = '#ffffff'     # row background
NAVY = '#1e2761'     # title
TEAL = '#028090'    #Buttons
WHITE = '#ffffff'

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
        popup.configure(bg=BG)
        listbox = tkinter.Listbox(popup, width=70, height=12, font=('Consolas', 11))
        listbox.pack(padx=12, pady=12)
        if len(rows) == 0:
            listbox.insert(tkinter.END, 'No records found.')
        else:
            for row in rows:
                line = ''
                for item in row:
                    line += f'{str(item):<18}'
                listbox.insert(tkinter.END, line)

    # ----- helper functions to build styled widgets -----
    def make_label(parent, text):
        return tkinter.Label(parent, text=text, bg=CARD, fg=NAVY, font=('Segoe UI', 10))

    def make_entry(parent, width):
        return tkinter.Entry(parent, width=width, font=('Segoe UI', 10),
                             relief='solid', borderwidth=1)

    def make_button(parent, text, command):
        return tkinter.Button(parent, text=text, command=command,
                              bg=TEAL, fg=WHITE, font=('Segoe UI', 9, 'bold'),
                              relief='flat', padx=8, pady=3, cursor='hand2',
                              activebackground=NAVY, activeforeground=WHITE)

    def make_section(parent, heading):
        card = tkinter.Frame(parent, bg=CARD, padx=12, pady=10)
        tkinter.Label(card, text=heading, bg=CARD, fg=TEAL,
                      font=('Segoe UI', 11, 'bold')).pack(anchor='w', pady=(0, 6))
        row = tkinter.Frame(card, bg=CARD)
        row.pack(anchor='w')
        card.pack(fill='x', padx=12, pady=6)
        return row

    # ----- window -----
    main_window = tkinter.Tk()
    main_window.title('Airport Management System')
    main_window.geometry('1040x520')
    main_window.configure(bg=BG, padx=16, pady=16)

    tkinter.Label(main_window, text='Airport Management System',
                  bg=BG, fg=NAVY, font=('Segoe UI', 20, 'bold')).pack(pady=(0, 12))

    # Plane section
    pf = make_section(main_window, 'Planes')
    make_label(pf, 'Model:').pack(side='left')
    model_entry = make_entry(pf, 8); model_entry.pack(side='left', padx=(0, 8))
    make_label(pf, 'Capacity:').pack(side='left')
    capacity_entry = make_entry(pf, 8); capacity_entry.pack(side='left', padx=(0, 8))
    make_label(pf, 'PlaneID:').pack(side='left')
    plane_id_entry = make_entry(pf, 5); plane_id_entry.pack(side='left', padx=(0, 8))
    make_button(pf, 'Add', add_plane).pack(side='left', padx=2)
    make_button(pf, 'Update', update_plane).pack(side='left', padx=2)
    make_button(pf, 'Delete', delete_plane).pack(side='left', padx=2)
    make_button(pf, 'View Planes', view_planes).pack(side='left', padx=2)

    # Passenger section
    paf = make_section(main_window, 'Passengers')
    make_label(paf, 'First:').pack(side='left')
    first_entry = make_entry(paf, 8); first_entry.pack(side='left', padx=(0, 8))
    make_label(paf, 'Last:').pack(side='left')
    last_entry = make_entry(paf, 8); last_entry.pack(side='left', padx=(0, 8))
    make_label(paf, 'PassengerID:').pack(side='left')
    passenger_id_entry = make_entry(paf, 5); passenger_id_entry.pack(side='left', padx=(0, 8))
    make_button(paf, 'Add', add_passenger).pack(side='left', padx=2)
    make_button(paf, 'Update', update_passenger).pack(side='left', padx=2)
    make_button(paf, 'Delete', delete_passenger).pack(side='left', padx=2)
    make_button(paf, 'View Passengers', view_passengers).pack(side='left', padx=2)

    # Flight section
    ff = make_section(main_window, 'Flights')
    make_label(ff, 'Dest:').pack(side='left')
    dest_entry = make_entry(ff, 8); dest_entry.pack(side='left', padx=(0, 8))
    make_label(ff, 'Time:').pack(side='left')
    time_entry = make_entry(ff, 12); time_entry.pack(side='left', padx=(0, 8))
    make_label(ff, 'PlaneID:').pack(side='left')
    flight_plane_entry = make_entry(ff, 5); flight_plane_entry.pack(side='left', padx=(0, 8))
    make_label(ff, 'FlightID:').pack(side='left')
    flight_id_entry = make_entry(ff, 5); flight_id_entry.pack(side='left', padx=(0, 8))
    make_button(ff, 'Add', add_flight).pack(side='left', padx=2)
    make_button(ff, 'Update', update_flight).pack(side='left', padx=2)
    make_button(ff, 'Delete', delete_flight).pack(side='left', padx=2)
    make_button(ff, 'View Flights', view_flights).pack(side='left', padx=2)

    # Ticket section
    tf = make_section(main_window, 'Tickets')
    make_label(tf, 'PassengerID:').pack(side='left')
    ticket_passenger_entry = make_entry(tf, 5); ticket_passenger_entry.pack(side='left', padx=(0, 8))
    make_label(tf, 'FlightID:').pack(side='left')
    ticket_flight_entry = make_entry(tf, 5); ticket_flight_entry.pack(side='left', padx=(0, 8))
    make_label(tf, 'TicketID:').pack(side='left')
    ticket_id_entry = make_entry(tf, 5); ticket_id_entry.pack(side='left', padx=(0, 8))
    make_button(tf, 'Book', book_ticket).pack(side='left', padx=2)
    make_button(tf, 'Update', update_ticket).pack(side='left', padx=2)
    make_button(tf, 'Delete', delete_ticket).pack(side='left', padx=2)
    make_button(tf, 'View Tickets', view_tickets).pack(side='left', padx=2)

    # Quit
    tkinter.Button(main_window, text='Quit', command=main_window.destroy,
                   bg='#c0392b', fg=WHITE, font=('Segoe UI', 9, 'bold'),
                   relief='flat', padx=12, pady=4, cursor='hand2').pack(pady=14)

    tkinter.mainloop()

if __name__ == '__main__':
    main()