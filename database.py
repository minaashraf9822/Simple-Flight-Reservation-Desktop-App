import sqlite3
import os

DATABASE_NAME = "flights.db"

def initialize_database():
    """
    Initializes the SQLite database by creating the reservations table.
    """
    conn = None
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        # Create the 'reservations' table with the specified columns
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                flight_number TEXT NOT NULL,
                departure TEXT NOT NULL,
                destination TEXT NOT NULL,
                date TEXT NOT NULL,
                seat_number TEXT NOT NULL
            );
        ''')
        
        conn.commit()
        print("Database 'flights.db' initialized successfully with the 'reservations' table.")

    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()

def add_sample_data():
    """
    Adds sample reservation data to the 'reservations' table if it's empty.
    """
    conn = None
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        # Check if the reservations table already has data to avoid duplicates
        cursor.execute("SELECT COUNT(*) FROM reservations")
        count = cursor.fetchone()[0]
        
        if count == 0:
            sample_reservations = [
                ('John Doe', 'AA101', 'New York', 'Los Angeles', '2025-11-15', '12A'),
                ('Jane Smith', 'UA202', 'Chicago', 'Miami', '2025-11-16', '7B'),
                ('Peter Jones', 'DL303', 'Boston', 'San Francisco', '2025-11-17', '21C')
            ]
            
            cursor.executemany("INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number) VALUES (?, ?, ?, ?, ?, ?)", sample_reservations)
            conn.commit()
            print("Sample data added to the reservations table.")
        else:
            print("Sample data already exists in the reservations table.")

    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    initialize_database()
    add_sample_data()