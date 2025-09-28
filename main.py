import tkinter as tk
from tkinter import ttk
import database
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
# --- REMOVE THIS LINE: from edit_reservation import EditReservationPage ---

class FlightApp(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)

        self.title("Flight Reservation System")
        self.geometry("800x600")

        container = ttk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # --- UPDATED: The loop no longer includes EditReservationPage ---
        for F in (HomePage, BookingPage, ReservationsPage): 
            frame_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[frame_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.show_frame("HomePage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

if __name__ == "__main__":
    database.initialize_database()
    app = FlightApp()
    app.mainloop()