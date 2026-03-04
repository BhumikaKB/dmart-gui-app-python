import tkinter as tk
from tkinter import *

def show_added2cart(new_canvas3,images,cart_frame,man,btm_bttn):
    # Hide only specified widgets
    for widget in cart_frame.winfo_children():
        if isinstance(widget, tk.Label) and (widget.cget("text") == "No items in your cart" or widget.cget("text") == "Browse from our wide variety of products &\nexciting offers"):
            widget.place_forget()

        elif widget == man:#for img
            man.place_forget()

        elif widget == btm_bttn:#for bttn
            btm_bttn.place_forget()
        
    sub_canvas = tk.Canvas(new_canvas3, bg="white", borderwidth=8, highlightthickness=7, width=280, height=120)
    new_canvas3.create_window((180,130), window=sub_canvas)

    lbl= tk.Label(sub_canvas, text="You Save \n₹60", font=("Helvetica", 10), fg="green", bg="#F0FFF0")
    lbl.place(relx=0.85, rely=0.50, anchor="center")    
    
    sub_canvas_lbl= tk.Label(sub_canvas, text= "How to win Friends And Influence\nPeople By Dale Carnegie: 1 Init", font=("Helvetica", 8, "bold"), fg="gray", bg="white")
    sub_canvas_lbl.place(relx=0.61, rely=0.19, anchor="center")
    sub_canvas_lbl= tk.Label(sub_canvas, text= "You Pay", font=("Helvetica", 8), fg="gray", bg="white")
    sub_canvas_lbl.place(relx=0.38, rely=0.42, anchor="center")
    sub_canvas_lbl= tk.Label(sub_canvas, text= "₹ 139", font=("Helvetica", 8, "bold"), fg="gray", bg="white")
    sub_canvas_lbl.place(relx=0.38, rely=0.55, anchor="center")

    add_cart_btn=tk.Button(sub_canvas, text="🗑", bg="green", fg="white", borderwidth=0)
    add_cart_btn.place(x=105, y=105, width=30, height=24)
    add_cart_lbl=tk.Label(sub_canvas, text="1", bg="white", fg="black", borderwidth=1)
    add_cart_lbl.place(x=135, y=105, width=40, height=24)    
    add_cart_btn=tk.Button(sub_canvas, text="+", bg="green", fg="white", borderwidth=0)
    add_cart_btn.place(x=175, y=105, width=30, height=24)
    add_cart_lbl=tk.Label(sub_canvas, text="1 Unit", bg="white", fg="black", borderwidth=1)
    add_cart_lbl.place(x=25, y=105, width=70, height=24)

    images['book']=PhotoImage(file="book.png")
    book_lbl=tk.Label(sub_canvas, image=images['book'],borderwidth=0)
    book_lbl.place(relx=0.17, rely=0.34, anchor="center")

def update_cart_page(cart_frame,images):
    # Create a sub-canvas2 to display new cart items
    sub_canvas2 = tk.Canvas(cart_frame, bg="white", borderwidth=8, highlightthickness=7, width=280, height=120)
    sub_canvas2.place(x=25, y=90) 

    lbl= tk.Label(cart_frame, text="My Cart", font=("Helvetica", 10, "bold"), fg="black", bg="white")
    lbl.place(relx=0.14, rely=0.15, anchor="center")

    lbl= tk.Label(sub_canvas2, text="You Save \n₹60", font=("Helvetica", 10), fg="green", bg="#F0FFF0")
    lbl.place(relx=0.85, rely=0.50, anchor="center")    
    
    # Add new labels to the sub-canvas
    sub_canvas_lbl = tk.Label(sub_canvas2, text="How to Win Friends And Influence\nPeople By Dale Carnegie: 1 Init", 
                              font=("Helvetica", 8, "bold"), fg="gray", bg="white")
    sub_canvas_lbl.place(relx=0.61, rely=0.19, anchor="center")
    
    sub_canvas_lbl = tk.Label(sub_canvas2, text="You Pay", font=("Helvetica", 8), fg="gray", bg="white")
    sub_canvas_lbl.place(relx=0.38, rely=0.42, anchor="center")
    
    sub_canvas_lbl = tk.Label(sub_canvas2, text="₹ 139", font=("Helvetica", 8, "bold"), fg="gray", bg="white")
    sub_canvas_lbl.place(relx=0.38, rely=0.55, anchor="center")

    # Add buttons to the sub-canvas
    add_cart_btn = tk.Button(sub_canvas2, text="🗑", bg="green", fg="white", borderwidth=0)
    add_cart_btn.place(x=105, y=105, width=30, height=24)
    
    add_cart_lbl = tk.Label(sub_canvas2, text="1", bg="white", fg="black", borderwidth=1)
    add_cart_lbl.place(x=135, y=105, width=40, height=24)
    
    add_cart_btn = tk.Button(sub_canvas2, text="+", bg="green", fg="white", borderwidth=0)
    add_cart_btn.place(x=175, y=105, width=30, height=24)
    
    add_cart_lbl = tk.Label(sub_canvas2, text="1 Unit", bg="white", fg="black", borderwidth=1)
    add_cart_lbl.place(x=25, y=105, width=70, height=24)

    # Add image of the book to the sub-canvas
    images['book'] = PhotoImage(file="book.png")
    book_lbl = tk.Label(sub_canvas2, image=images['book'], borderwidth=0)
    book_lbl.place(relx=0.17, rely=0.34, anchor="center")
