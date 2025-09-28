import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

DATABASE_NAME = "flights.db"

class EditReservationPage(tk.Toplevel):
    def __init__(self, parent, reservation_data, controller):
        tk.Toplevel.__init__(self, parent)
        self.controller = controller
        self.title("Edit Reservation")
        self.geometry("400x300")
        
        # Unpack the reservation data
        self.reservation_id = reservation_data[0]
        self.original_flight_number = reservation_data[2] # Store the original flight number

        form_frame = ttk.Frame(self, padding="20")
        form_frame.pack(fill="both", expand=True)

        # --- Input Fields ---
        ttk.Label(form_frame, text="Flight Number:").grid(row=0, column=0, sticky="w", pady=5)
        self.flight_number_entry = ttk.Entry(form_frame)
        self.flight_number_entry.insert(0, reservation_data[2])
        self.flight_number_entry.config(state='readonly') # Flight number should not be editable
        self.flight_number_entry.grid(row=0, column=1, sticky="ew", pady=5)

        ttk.Label(form_frame, text="Passenger Name:").grid(row=1, column=0, sticky="w", pady=5)
        self.name_entry = ttk.Entry(form_frame)
        self.name_entry.insert(0, reservation_data[1])
        self.name_entry.grid(row=1, column=1, sticky="ew", pady=5)

        ttk.Label(form_frame, text="Departure:").grid(row=2, column=0, sticky="w", pady=5)
        self.departure_entry = ttk.Entry(form_frame)
        self.departure_entry.insert(0, reservation_data[3])
        self.departure_entry.grid(row=2, column=1, sticky="ew", pady=5)
        
        ttk.Label(form_frame, text="Destination:").grid(row=3, column=0, sticky="w", pady=5)
        self.destination_entry = ttk.Entry(form_frame)
        self.destination_entry.insert(0, reservation_data[4])
        self.destination_entry.grid(row=3, column=1, sticky="ew", pady=5)

        ttk.Label(form_frame, text="Date:").grid(row=4, column=0, sticky="w", pady=5)
        self.date_entry = ttk.Entry(form_frame)
        self.date_entry.insert(0, reservation_data[5])
        self.date_entry.grid(row=4, column=1, sticky="ew", pady=5)
        
        ttk.Label(form_frame, text="Seat Number:").grid(row=5, column=0, sticky="w", pady=5)
        self.seat_number_entry = ttk.Entry(form_frame)
        self.seat_number_entry.insert(0, reservation_data[6])
        self.seat_number_entry.grid(row=5, column=1, sticky="ew", pady=5)

        # --- Update Button ---
        update_btn = ttk.Button(form_frame, text="Update", command=self.update_reservation)
        update_btn.grid(row=6, column=0, columnspan=2, pady=10)

    def update_reservation(self):
        updated_name = self.name_entry.get()
        updated_departure = self.departure_entry.get()
        updated_destination = self.destination_entry.get()
        updated_date = self.date_entry.get()
        updated_seat_number = self.seat_number_entry.get()

        if not updated_name or not updated_departure or not updated_destination or not updated_date or not updated_seat_number:
            messagebox.showwarning("Input Error", "All fields are required.")
            return

        conn = None
        try:
            conn = sqlite3.connect(DATABASE_NAME)
            cursor = conn.cursor()
            
            cursor.execute("UPDATE reservations SET name=?, departure=?, destination=?, date=?, seat_number=? WHERE id=?",
                           (updated_name, updated_departure, updated_destination, updated_date, updated_seat_number, self.reservation_id))
            conn.commit()
            
            messagebox.showinfo("Success", "Reservation updated successfully.")
            self.destroy()
            self.controller.show_frame("ReservationsPage") # Go back and refresh the list
            
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Error updating reservation: {e}")
        finally:
            if conn:
                conn.close()