#THIS PROGRAM WILL DELETE ALL DATA FROM YOUR DATABASE
#USE FOR DEBUGGING PURPOSES ONLY
#REMOVE ALL COMMENTS (Ctrl + /) BELOW THIS LINE TO PROCEED

# import sqlite3

# def main():
#     conn = sqlite3.connect('airport.db')
#     cur = conn.cursor()
    
#     cur.execute('''DROP TABLE IF EXISTS Passenger''')
#     cur.execute('''DROP TABLE IF EXISTS Plane''')
#     cur.execute('''DROP TABLE IF EXISTS Flight''')
#     cur.execute('''DROP TABLE IF EXISTS Ticket''')
    
    
#     conn.commit()
#     conn.close()

# if __name__ == '__main__':
#     main()