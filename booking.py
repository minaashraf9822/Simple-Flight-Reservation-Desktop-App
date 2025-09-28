import tkinter as tk
from tkinter import ttk

class BookingPage(ttk.Frame):
    def __init__(self, parent, controller):
        ttk.Frame.__init__(self, parent)
        self.controller = controller

        label = ttk.Label(self, text="Flight Booking Page", font=("Arial", 24))
        label.pack(pady=10, padx=10)

        # Frame for the input fields
        form_frame = ttk.Frame(self)
        form_frame.pack(pady=20, padx=20)

        # Passenger Name
        ttk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky="w", pady=5, padx=5)
        self.name_entry = ttk.Entry(form_frame)
        self.name_entry.grid(row=0, column=1, sticky="ew", pady=5, padx=5)

        # Flight Number
        ttk.Label(form_frame, text="Flight Number:").grid(row=1, column=0, sticky="w", pady=5, padx=5)
        self.flight_number_entry = ttk.Entry(form_frame)
        self.flight_number_entry.grid(row=1, column=1, sticky="ew", pady=5, padx=5)

        # Departure
        ttk.Label(form_frame, text="Departure:").grid(row=2, column=0, sticky="w", pady=5, padx=5)
        self.departure_entry = ttk.Entry(form_frame)
        self.departure_entry.grid(row=2, column=1, sticky="ew", pady=5, padx=5)

        # Destination
        ttk.Label(form_frame, text="Destination:").grid(row=3, column=0, sticky="w", pady=5, padx=5)
        self.destination_entry = ttk.Entry(form_frame)
        self.destination_entry.grid(row=3, column=1, sticky="ew", pady=5, padx=5)
        
        # Date
        ttk.Label(form_frame, text="Date:").grid(row=4, column=0, sticky="w", pady=5, padx=5)
        self.date_entry = ttk.Entry(form_frame)
        self.date_entry.grid(row=4, column=1, sticky="ew", pady=5, padx=5)
        
        # Seat Number
        ttk.Label(form_frame, text="Seat Number:").grid(row=5, column=0, sticky="w", pady=5, padx=5)
        self.seat_number_entry = ttk.Entry(form_frame)
        self.seat_number_entry.grid(row=5, column=1, sticky="ew", pady=5, padx=5)

        # Submit Button
        submit_btn = ttk.Button(form_frame, text="Submit Reservation", command=self.submit_reservation)
        submit_btn.grid(row=6, column=0, columnspan=2, pady=10)

        # Back to Home Button
        back_btn = ttk.Button(self, text="Back to Home", command=lambda: controller.show_frame("HomePage"))
        back_btn.pack(pady=10)

    def submit_reservation(self):
        # We'll add the database logic here later
        print("Submitting reservation...")
        # Placeholder for now