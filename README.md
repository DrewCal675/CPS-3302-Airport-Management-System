# CPS-3302-Airport-Management-System
# Airport Management System

A desktop GUI application built with Python and SQLite for managing a single airport's planes, passengers, flights, and ticket bookings.

## Team
- Mike
- Drew

## Features
- Add, view, update, and delete Planes, Passengers, Flights, and Tickets (full CRUD)
- Book tickets that link a passenger to a flight
- View Tickets displays passenger names and flight details using a multi-table query

## Technology
- Python (Tkinter GUI)
- SQLite database (airport.db)

## Database Tables
- Plane (PlaneID, Model, Capacity)
- Passenger (PassengerID, FirstName, LastName)
- Flight (FlightID, Time, Destination, PlaneID)
- Ticket (TicketID, PassengerID, FlightID)

## How to Run
1. Create the database: `python create_tables.py`
2. Launch the app: `python main.py`
