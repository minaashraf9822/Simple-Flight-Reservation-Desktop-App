import tkinter as tk
from tkinter import ttk

class HomePage(ttk.Frame):
    def __init__(self, parent, controller):
        ttk.Frame.__init__(self, parent)
        self.controller = controller

        # Label for the Home Page
        label = ttk.Label(self, text="Home Page", font=("Arial", 24))
        label.pack(pady=10, padx=10)

        # Button to go to the Flight Booking Page
        book_flight_btn = ttk.Button(self, text="Book Flight",
                                    command=lambda: controller.show_frame("BookingPage"))
        book_flight_btn.pack(pady=10)

        # Button to go to the View Reservations Page
        view_reservations_btn = ttk.Button(self, text="View Reservations",
                                         command=lambda: controller.show_frame("ReservationsPage"))
        view_reservations_btn.pack(pady=10)

        # We'll add a 'show_frame' method to the main app to handle navigation
        # This part of the code assumes that the main app has a 'show_frame' method