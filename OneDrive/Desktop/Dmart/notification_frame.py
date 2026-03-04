import tkinter as tk
from tkinter import PhotoImage

def bell_button_callback():
    pass

def label_button_callback():
    pass

# notificatn frame
def create_notification_frame(root, images, show_home_page, show_cart_page):
    
    not_frame = tk.Frame(root, bg="white")
    not_canvas = tk.Canvas(not_frame, height=45, bg="white", bd=0, highlightthickness=1)
    not_canvas.pack(fill="x", side="top")
    not_canvas.create_line(0, 0, 360, 0, fill="white", width=5)

    search_bttn = tk.Button(not_frame, image=images['searchicon'], bg="white", borderwidth=0)
    search_bttn.place(x=200, y=8, width=28, height=28)

    ready = tk.Label(not_frame, image=images['ready'], bg="white", borderwidth=0)
    ready.place(x=40, y=2, width=95, height=37)

    three_bttn = tk.Button(not_frame, image=images['three_img'], borderwidth=0)
    three_bttn.place(x=12, y=7, width=25, height=22)

    cart_icon_bttn = tk.Button(not_frame, image=images['cart_icon_img'], bg="white", borderwidth=0,command=show_cart_page)
    cart_icon_bttn.place(x=280, y=8, width=28, height=28)

    circle = tk.Button(not_frame, image=images['circle'], borderwidth=0)
    circle.place(x=277, y=7, width=15, height=14)
    circle_number = tk.Label(not_frame, text="0", font=("Helvetica", 7), fg="black", bg="#FFCC00")
    circle_number.place(x=280, y=9, width=10, height=10)

    bell = tk.Button(not_frame, image=images['bell'], bg="white", borderwidth=0, command= bell_button_callback)
    bell.place(x=240, y=8, width=28, height=28)
    
    profile_bttn = tk.Button(not_frame, image=images['profileicon2'], bg="white", borderwidth=0)
    profile_bttn.place(x=320, y=8, width=28, height=28)

# Bottom button
    btm_bttn = tk.Button(not_frame, text="CONTINUE SHOPPING", bg="green", fg="white", borderwidth=0, command=show_home_page)
    btm_bttn.place(x=120, y=320, width=130, height=24)

# Cart window message and image
    cart_label = tk.Label(not_frame, text="No Notification Right Now", font=("Helvetica", 11), bg="white", fg="black")
    cart_label.place(relx=0.5, rely=0.54, anchor="center")

    cart_label2 = tk.Label(not_frame, text="You are up to date", font=("Helvetica", 10), bg="white", fg="gray")
    cart_label2.place(relx=0.5, rely=0.59, anchor="center")
    
    images['no_notifi'] = PhotoImage(file="no_notifi1.png")  # notification image
    no_notifi = tk.Label(not_frame, image=images['no_notifi'], bg="white", borderwidth=0)
    no_notifi.place(x=83, y=55, width=200, height=200)

    not_canvas2 = tk.Canvas(not_frame, height=105, bg="white", bd=0, highlightthickness=1)
    not_canvas2.pack(fill="x", side="bottom")
    not_canvas2.create_line(0, 0, 360, 0, fill="white", width=4)

    label_btn=tk.Label(not_canvas2, text="FAQs  |  Privacy Policy  |  \nPricing, Delivery, Return and Refund Policy  |\nTerms and Conditions  |  Disclaimer  |  Contact Us  | \nAbout Us  |  Join Us  |  Pickup Points",bg="white",fg="gray",font=("sans-serif",8))
    label_btn.place(x=68,y=10)
    label_btn.bind("<Button-1>", lambda e: label_button_callback())

    label_btn=tk.Label(not_canvas2, text="Download Dmart Ready Mobile App Now!!",bg="white",fg="gray",font=("sans-serif",8))
    label_btn.place(x=85,y=80)
    return not_frame
