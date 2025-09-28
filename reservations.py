import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
# NEW: Import our edit page
from edit_reservation import EditReservationPage

# Define the database name to connect
DATABASE_NAME = "flights.db"

class ReservationsPage(ttk.Frame):
    def __init__(self, parent, controller):
        ttk.Frame.__init__(self, parent)
        self.controller = controller

        label = ttk.Label(self, text="Reservation List", font=("Arial", 24))
        label.pack(pady=10, padx=10)

        # Frame for the buttons
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=10)

        # Edit and Delete buttons for each entry
        edit_btn = ttk.Button(button_frame, text="Edit", command=self.edit_reservation)
        edit_btn.pack(side="left", padx=5)
        
        delete_btn = ttk.Button(button_frame, text="Delete", command=self.delete_reservation)
        delete_btn.pack(side="left", padx=5)
        
        back_btn = ttk.Button(button_frame, text="Back to Home", command=lambda: controller.show_frame("HomePage"))
        back_btn.pack(side="right", padx=5)

        # Treeview to display the reservations in a table
        columns = ("id", "name", "flight_number", "departure", "destination", "date", "seat_number")
        self.reservations_tree = ttk.Treeview(self, columns=columns, show="headings")

        # Set headings for the columns
        self.reservations_tree.heading("id", text="ID")
        self.reservations_tree.heading("name", text="Passenger Name")
        self.reservations_tree.heading("flight_number", text="Flight #")
        self.reservations_tree.heading("departure", text="Departure")
        self.reservations_tree.heading("destination", text="Destination")
        self.reservations_tree.heading("date", text="Date")
        self.reservations_tree.heading("seat_number", text="Seat #")
        
        # Set column widths
        self.reservations_tree.column("id", width=30)
        self.reservations_tree.column("name", width=150)
        self.reservations_tree.column("flight_number", width=100)
        self.reservations_tree.column("departure", width=100)
        self.reservations_tree.column("destination", width=100)
        self.reservations_tree.column("date", width=100)
        self.reservations_tree.column("seat_number", width=80)
        
        self.reservations_tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.load_reservations()

    def load_reservations(self):
        # Clear existing data in the treeview
        for row in self.reservations_tree.get_children():
            self.reservations_tree.delete(row)

        conn = None
        try:
            conn = sqlite3.connect(DATABASE_NAME)
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM reservations")
            reservations = cursor.fetchall()
            
            for reservation in reservations:
                self.reservations_tree.insert("", tk.END, values=reservation)
        
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Error loading reservations: {e}")
        finally:
            if conn:
                conn.close()

    # --- UPDATED: Connect to the edit_reservation page ---
    def edit_reservation(self):
        selected_item = self.reservations_tree.focus()
        if not selected_item:
            messagebox.showwarning("No Selection", "Please select a reservation to edit.")
            return

        reservation_data = self.reservations_tree.item(selected_item)['values']
        EditReservationPage(self.controller, reservation_data, self.controller)

    # --- UPDATED: Add the logic to delete a reservation ---
    def delete_reservation(self):
        selected_item = self.reservations_tree.focus()
        if not selected_item:
            messagebox.showwarning("No Selection", "Please select a reservation to delete.")
            return

        reservation_id = self.reservations_tree.item(selected_item)['values'][0]
        
        if messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete this reservation?"):
            conn = None
            try:
                conn = sqlite3.connect(DATABASE_NAME)
                cursor = conn.cursor()
                cursor.execute("DELETE FROM reservations WHERE id=?", (reservation_id,))
                conn.commit()
                messagebox.showinfo("Success", "Reservation deleted successfully.")
                self.load_reservations()
            except sqlite3.Error as e:
                messagebox.showerror("Database Error", f"Error deleting reservation: {e}")
            finally:
                if conn:
                    conn.close()