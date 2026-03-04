import tkinter as tk
from tkinter import PhotoImage, ttk
from searchbar import on_search
from notification_frame import create_notification_frame
from added_2_cart import show_added2cart
from added_2_cart import update_cart_page

root = tk.Tk()
root.title("DMart App")  
root.geometry("360x500")  
root.resizable(False, False)

# Keep the Tkinter window always on top
root.wm_attributes("-topmost", True)

def show_cart_page():
    """Switch to the Cart Page."""
    home_container.pack_forget()  # Hide the home page
    notification_frame.pack_forget()
    cart_frame.pack(fill="both", expand=True)  # Show the cart page

def show_home_page():
    """Switch to the Home Page."""
    notification_frame.pack_forget()
    cart_frame.pack_forget()  # Hide the cart page
    home_container.pack(fill="both", expand=True)  # Show the home page
    # Update the scroll region dynamically
    home_canvas.update_idletasks()
    home_canvas.config(scrollregion=home_canvas.bbox("all"))

def change_image():
    """Change the image every 5 seconds."""
    # List of images to display
    image_list = ['hmpg1.png', 'hmpg2.png', 'hmpg3.png', 'hmpg4.png', 'hmpg5.png']

    # Get the current image index
    current_image = images.get('current_img', 0)
    next_image = (current_image + 1) % len(image_list)  # Loop through the images

    # Set the next image in the 'current_img' key
    images['current_img'] = next_image

    # Change the image on the label
    home_label.config(image=images[f'img_{next_image}'])

    # Schedule the next image change after 5 seconds
    root.after(5000, change_image)

def on_mouse_scroll(event):
    """Handle mouse scrolling."""
    direction = -1 if event.delta > 0 else 1
    for _ in range(5):  
            home_canvas.yview_scroll(direction, "units")
            home_canvas.update_idletasks()
       
def show_scrollbar(event):
    home_scrollbar.place(relx=1,rely=0,relheight=1,anchor="ne")
def hide_scrollbar(event):
    root.after(1000, lambda: home_scrollbar.place_forget())

def bell_button_callback():
    home_container.pack_forget()
    cart_frame.pack_forget()
    notification_frame.pack(fill="both",expand=True)

images = {}

# -----------------Scrollable Home Page-----------------------
home_container = tk.Frame(root, bg="#D3D3D3")
home_container.pack(fill="both", expand=True)

hm_top_canvas = tk.Canvas(home_container, height=85, bg="white", bd=0, highlightthickness=0)
hm_top_canvas.pack(fill="x", side="top")
hm_top_canvas.create_line(0, 0, 360, 0, fill="white", width=6)

#create_search_bar(hm_top_canvas)#calling searchbar func to display s.bar
images['srch'] = PhotoImage(file="search_bar.png")  
srch = tk.Button(hm_top_canvas, image=images['srch'], bg="white", borderwidth=0,command=on_search(root))
srch.place(x=0, y=13, width=360, height=100)

# Create a canvas and scrollbar for the home page
home_canvas = tk.Canvas(home_container, bg="#F0FFF0", highlightthickness=0)
home_canvas.pack(side="left", fill="both", expand=True)
# Minimalistic scrollbar
home_scrollbar = ttk.Scrollbar(home_container,orient="vertical",command=home_canvas.yview,style="Custom.Vertical.TScrollbar")
home_canvas.configure(yscrollcommand=home_scrollbar.set)

# Load images to switch between
images['img_0'] = PhotoImage(file="hmpg1.png")
images['img_1'] = PhotoImage(file="hmpg2.png")
images['img_2'] = PhotoImage(file="hmpg3.png")
images['img_3'] = PhotoImage(file="hmpg4.png")
images['img_4'] = PhotoImage(file="hmpg5.png")

#location txt on rectangle
x1,y1=0,60
x2,y2=100,120
radius=15

# rounded corners using ovals n body as rect
home_canvas.create_oval(x2 - 2*radius, y1, x2, y1 + 2*radius, outline="white", fill="white", width=2)  
home_canvas.create_rectangle(x1 , y1, x2 - radius, y2, outline="white", fill="white", width=2)  
home_canvas.create_rectangle(x1, y1 + radius, x2, y2 , outline="white", fill="white", width=2)  
home_canvas.create_rectangle(0, 52, 100, 56, outline="#F0FFF0", fill="#F0FFF0", width=2)  

# delivery time text widget
text_widget1 = tk.Text(home_canvas, height=1, width=30, font=("Helvetica", 9), bg="#F0FFF0", bd=0, wrap="word")
text_widget1.insert("1.0", "Earliest Home Delivery available")
text_widget1.tag_add("highlight1", "1.8", "1.22")
text_widget1.tag_config("highlight1", foreground="green")
home_canvas.create_window(110, 60, window=text_widget1, anchor="nw")

text_widget2 = tk.Text(home_canvas, height=1, width=30, font=("Helvetica", 9, "bold"), bg="#F0FFF0", bd=0, wrap="word")
text_widget2.insert("1.0", "Tomorrow 07:00 AM - 10:00 AM")
home_canvas.create_window(135, 80, window=text_widget2, anchor="nw")

text_widget1.config(state="disabled")# Disable editing in the Text widgets
text_widget2.config(state="disabled")

images['clock']=PhotoImage(file="clock.png")
home_label = tk.Label(home_canvas, image=images['clock'], borderwidth=0)
home_canvas.create_window((112, 80), window=home_label, anchor="nw", width=18, height=18)

# Create the label that will display the images
home_label = tk.Label(home_canvas, image=images['img_0'], borderwidth=0)
home_canvas.create_window((0, 107), window=home_label, anchor="nw", width=360, height=163)

# Create the white canvas *widget*
white_canvas = tk.Canvas(home_canvas, bg="white", borderwidth=8, highlightthickness=7,width=330, height=163)
# Create the window on the canvas *using the widget*
home_canvas.create_window((0, 271), window=white_canvas, anchor="nw")
home_label1 = tk.Label(white_canvas, text="Popular Categories", font=("Helvetica", 12,"bold"), bg="white", fg="black")#label on widget
home_label1.place(relx=0.03, rely=0.07, anchor="nw")

#section 2
images['discount']=PhotoImage(file="discount_dmart.png")
new_canvas1 = tk.Canvas(home_canvas, bg="white", borderwidth=8, highlightthickness=7, width=images['discount'].width(), height=images['discount'].height())
new_cnvs_lbl = tk.Label(new_canvas1, image=images['discount'], borderwidth=0)
new_cnvs_lbl.place(relx=0.5, rely=0.5, anchor="center")
home_canvas.create_window((0, 450), window=new_canvas1, anchor="nw")#new canvas for section
# to scroll the 2nd sectn
home_canvas.update_idletasks()
home_canvas.config(scrollregion=home_canvas.bbox("all"))

#section 3
images['winter']=PhotoImage(file="winter_store.png")
new_canvas2 = tk.Canvas(home_canvas, bg="white", borderwidth=8, highlightthickness=7, width=images['winter'].width(), height=images['winter'].height())
new_cnvs_lbl=tk.Label(new_canvas2, image=images['winter'],borderwidth=0)
new_cnvs_lbl.place(relx=0.5, rely=0.5, anchor="center")
home_canvas.create_window((0, 705), window=new_canvas2, anchor="nw")#new canvas for section
# to scroll the 3rd sectn
home_canvas.update_idletasks()
home_canvas.config(scrollregion=home_canvas.bbox("all"))

#section 4
new_canvas3 = tk.Canvas(home_canvas, bg="#e0f7fa", borderwidth=8, highlightthickness=7, width=330, height=225)
new_canvas3_lbl= tk.Label(new_canvas3, text= "Just Launched Books\t\tView", font=("Helvetica", 12, "bold"), fg="black", bg="#e0f7fa")
new_canvas3_lbl.place(relx=0.49, rely=0.12, anchor="center")
home_canvas.create_window((0, 850), window=new_canvas3, anchor="nw")#new canvas for section

sub_canvas = tk.Canvas(new_canvas3, bg="white", borderwidth=8, highlightthickness=7, width=280, height=120)
new_canvas3.create_window((180,130), window=sub_canvas)
sub_canvas_lbl= tk.Label(sub_canvas, text= "How to win Friends And Influence\nPeople By Dale Carnegie: 1 Init", font=("Helvetica", 8, "bold"), fg="gray", bg="white")
sub_canvas_lbl.place(relx=0.61, rely=0.19, anchor="center")
sub_canvas_lbl= tk.Label(sub_canvas, text= "MRP    DMart", font=("Helvetica", 8), fg="gray", bg="white")
sub_canvas_lbl.place(relx=0.58, rely=0.37, anchor="center")
sub_canvas_lbl= tk.Label(sub_canvas, text= "₹199    ₹139\n(Inclusive of all taxes)", font=("Helvetica", 8, "bold"), fg="gray", bg="white")
sub_canvas_lbl.place(relx=0.58, rely=0.57, anchor="center")

add_cart_btn=tk.Button(sub_canvas, text="ADD TO CART", bg="green", fg="white", borderwidth=0,command=lambda: [(show_added2cart(new_canvas3,images,cart_frame,man,btm_bttn)),(update_cart_page(cart_frame,images))])
add_cart_btn.place(x=105, y=105, width=170, height=24)
add_cart_btn=tk.Button(sub_canvas, text="1 Unit", bg="white", fg="gray", borderwidth=1)
add_cart_btn.place(x=25, y=105, width=70, height=24)

images['book']=PhotoImage(file="book.png")
book_lbl=tk.Label(sub_canvas, image=images['book'],borderwidth=0)
book_lbl.place(relx=0.17, rely=0.34, anchor="center")

# to scroll the 4th sectn
home_canvas.update_idletasks()
home_canvas.config(scrollregion=home_canvas.bbox("all"))

#section 5
images['icecream']=PhotoImage(file="icecream.png")
images['bread']=PhotoImage(file="bread.png")
new_canvas4 = tk.Canvas(home_canvas, bg="white", borderwidth=8, highlightthickness=7, width=330, height=163)
new_cnvs_lbl=tk.Label(new_canvas4, image=images['icecream'],borderwidth=0)
new_cnvs_lbl.place(relx=0.5, rely=0.5, anchor="e")
new_cnvs_lbl=tk.Label(new_canvas4, image=images['bread'],borderwidth=0)
new_cnvs_lbl.place(relx=0.5, rely=0.5, anchor="w")
home_canvas.create_window((0, 1060), window=new_canvas4, anchor="nw")#new canvas for section
# to scroll the 4th sectn
home_canvas.update_idletasks()
home_canvas.config(scrollregion=home_canvas.bbox("all"))

#buttons of popular categories
images['dairy_img'] = PhotoImage(file="dairy.png")#dairy bttn
dairy_bttn = tk.Button(white_canvas, image=images['dairy_img'], borderwidth=0)
dairy_bttn.place(x=20, y=59, width=75, height=74)
pc_label1 = tk.Label(white_canvas, text="Dairy", font=("Helvetica", 12), bg="white", fg="black")#dairy label
pc_label1.place(relx=0.1, rely=0.69, anchor="nw")

images['tea_img'] = PhotoImage(file="tea.png")#tea bttn
tea_bttn = tk.Button(white_canvas, image=images['tea_img'], borderwidth=0)
tea_bttn.place(x=105, y=59, width=75, height=75)
pc_label2 = tk.Label(white_canvas, text="Tea", font=("Helvetica", 12), bg="white", fg="black")#tea label
pc_label2.place(relx=0.34, rely=0.69, anchor="nw")

images['softdrink_img'] = PhotoImage(file="softdrink.png")#softdrink bttn
softdrink_bttn = tk.Button(white_canvas, image=images['softdrink_img'], borderwidth=0)
softdrink_bttn.place(x=190, y=59, width=75, height=73)
pc_label3 = tk.Label(white_canvas, text="Soft Drinks", font=("Helvetica", 12), bg="white", fg="black")#coldrink label
pc_label3.place(relx=0.52, rely=0.69, anchor="nw")

images['cleaner_img'] = PhotoImage(file="cleaner.png")#cleaner bttn
cleaner_bttn = tk.Button(white_canvas, image=images['cleaner_img'], borderwidth=0)
cleaner_bttn.place(x=275, y=59, width=75, height=74)
pc_label4 = tk.Label(white_canvas, text="Cleaners", font=("Helvetica", 12), bg="white", fg="black")#cleaners label
pc_label4.place(relx=0.77, rely=0.69, anchor="nw")

# Widgets of the home page
images['cart_img'] = PhotoImage(file="cart_icon.png")
cart_bttn = tk.Button(home_container, image=images['cart_img'], borderwidth=0, command=show_cart_page)
cart_bttn.place(x=280, y=9, width=25, height=24)

# Circle image with number
images['circle'] = PhotoImage(file="circle.png")
circle = tk.Button(home_container, image=images['circle'], borderwidth=0)
circle.place(x=277, y=7, width=15, height=14)
circle_number = tk.Label(home_container, text="0", font=("Helvetica", 7), fg="black", bg="#FFCC00")
circle_number.place(x=280, y=9, width=10, height=10)

# Profile button
images['profileicon2'] = PhotoImage(file="profileicon2.png")
profile_bttn = tk.Button(home_container, image=images['profileicon2'], bg="white", borderwidth=0)
profile_bttn.place(x=320, y=8, width=28, height=28)

# Notification bell
images['bell'] = PhotoImage(file="bell.png")
bell = tk.Button(home_container, image=images['bell'], bg="white", borderwidth=0, command=bell_button_callback)
bell.place(x=240, y=8, width=28, height=28)

# Menu button
images['three_img'] = PhotoImage(file="threeicon.png")
three_bttn = tk.Button(home_container, image=images['three_img'], borderwidth=0)
three_bttn.place(x=12, y=7, width=25, height=22)

# DMart Ready logo
images['ready'] = PhotoImage(file="ready2.png")
ready = tk.Button(home_container, image=images['ready'], borderwidth=0)
ready.place(x=40, y=2, width=95, height=37)

# Allow the canvas to capture scroll events only when the mouse is over it
home_canvas.bind("<Enter>", lambda e: root.bind_all("<MouseWheel>", on_mouse_scroll))
home_canvas.bind("<Leave>", lambda e: root.unbind_all("<MouseWheel>"))

# Reset the view to the top of the canvas
home_canvas.yview_moveto(0)

# ----------------Cart frame--------------------
cart_frame = tk.Frame(root, bg="white")
cart_canvas = tk.Canvas(cart_frame, height=45, bg="white", bd=0, highlightthickness=1)
cart_canvas.pack(fill="x", side="top")
cart_canvas.create_line(0, 0, 360, 0, fill="white", width=5)

# Top right buttons on cart page
images['searchicon'] = PhotoImage(file="searchicon.png")
images['cart_icon_img'] = PhotoImage(file="cart_icon.png")

search_bttn = tk.Button(cart_frame, image=images['searchicon'], bg="white", borderwidth=0)
search_bttn.place(x=200, y=8, width=28, height=28)

ready = tk.Label(cart_frame, image=images['ready'], bg="white", borderwidth=0)
ready.place(x=40, y=2, width=95, height=37)

three_bttn = tk.Button(cart_frame, image=images['three_img'], borderwidth=0)
three_bttn.place(x=12, y=7, width=25, height=22)

cart_icon_bttn = tk.Button(cart_frame, image=images['cart_icon_img'], bg="white", borderwidth=0,command=show_cart_page)
cart_icon_bttn.place(x=280, y=8, width=28, height=28)

circle = tk.Button(cart_frame, image=images['circle'], borderwidth=0)
circle.place(x=277, y=7, width=15, height=14)
circle_number = tk.Label(cart_frame, text="0", font=("Helvetica", 7), fg="black", bg="#FFCC00")
circle_number.place(x=280, y=9, width=10, height=10)

bell = tk.Button(cart_frame, image=images['bell'], bg="white", borderwidth=0, command=bell_button_callback)
bell.place(x=240, y=8, width=28, height=28)

profile_bttn = tk.Button(cart_frame, image=images['profileicon2'], bg="white", borderwidth=0)
profile_bttn.place(x=320, y=8, width=28, height=28)

# Bottom button
btm_bttn = tk.Button(cart_frame, text="START SHOPPING", bg="green", fg="white", borderwidth=0, command=show_home_page)
btm_bttn.place(x=127, y=350, width=110, height=24)

# Cart window message and image
cart_label = tk.Label(cart_frame, text="No items in your cart", font=("Helvetica", 12), bg="white", fg="black")
cart_label.place(relx=0.5, rely=0.57, anchor="center")

cart_label2 = tk.Label(cart_frame, text="Browse from our wide variety of products &\nexciting offers", font=("Helvetica", 10), bg="white", fg="gray")
cart_label2.place(relx=0.5, rely=0.65, anchor="center")

images['man'] = PhotoImage(file="cartman.png")  # Cart image
man = tk.Label(cart_frame, image=images['man'], bg="white", borderwidth=0)
man.place(x=85, y=55, width=200, height=200)

images['no_notifi'] = PhotoImage(file="no_notifi1.png")#notifi img
notification_frame = create_notification_frame(root, images, show_home_page, show_cart_page)
notification_frame.pack(fill="both", expand=True)

# Start with the Home Page
show_home_page()
root.after(5000, change_image)  # Start changing images after 5 seconds
root.mainloop()
