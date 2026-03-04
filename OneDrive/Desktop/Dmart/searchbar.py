import tkinter as tk
from tkinter import *

def on_search(root):
    # Create a new window for search functionality
    search_window = tk.Frame(root, bg="white")

    # Create a canvas and search bar in the new window
    search_canvas = tk.Canvas(search_window, bg="white")
    search_canvas.pack(fill="both", expand=True)

    # Create a search entry widget inside the new window
    search_entry = tk.Entry(search_canvas, width=26, bg="#f0f0f0", fg="black", font=("Helvetica", 15))
    search_entry.place(x=9, y=50)
    
    # Add a placeholder label or icon for search
    search_icon = PhotoImage(file="search_icon_gray.png")  # Use your search icon
    search_icon_label = tk.Label(search_canvas, image=search_icon, bg="white")
    search_icon_label.place(x=20, y=53)

    # To prevent the image from being garbage collected
    search_icon_label.image = search_icon

    # If you want to handle the search query after typing, you can add a button or event
    search_button = tk.Button(search_canvas, text="Search", command=lambda: print(f"Searching for: {search_entry.get()}"))
    search_button.place(x=300, y=50)


