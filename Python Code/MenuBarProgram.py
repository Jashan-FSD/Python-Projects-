import tkinter as tk

root = tk.Tk()
root.geometry("400x600")
root.title("File Handling")

#color
menu_bar_color = "#383838"

#icons
toggle_icon = tk.PhotoImage(file="Icons/toggle_btn_icon.png")
home_icon = tk.PhotoImage(file="Icons/home_icon.png")
services_icon = tk.PhotoImage(file="Icons/services_icon.png")
updates_icon = tk.PhotoImage(file="Icons/updates_icon.png")
contact_icon = tk.PhotoImage(file="Icons/contact_icon.png")
about_icon = tk.PhotoImage(file="Icons/about_icon.png")
close_btn_icon = tk.PhotoImage(file="Icons/close_btn_icon.png")

def switch_indicator(indicator_lb, page): 
    home_button_indicator.config(bg=menu_bar_color)
    services_button_indicator.config(bg=menu_bar_color)
    updates_button_indicator.config(bg=menu_bar_color)
    contact_button_indicator.config(bg=menu_bar_color)
    about_button_indicator.config(bg=menu_bar_color)
    
    indicator_lb.config(bg="white")
    
    if menu_bar_frame.winfo_width() > 45:
        fold_menu_bar()
    
    for frame in page_frame.winfo_children():
        frame.destroy()
        
    page()

def extending_animation():
    current_width = menu_bar_frame.winfo_width()
    
    if not current_width > 200:
        current_width += 10
        menu_bar_frame.config(width=current_width)
        root.after(ms=8, func=extending_animation)

def folding_animation():
    current_width = menu_bar_frame.winfo_width()
    
    if current_width != 45:
        current_width -= 10
        menu_bar_frame.config(width=current_width)
        root.after(ms=8, func=folding_animation)

def extend_menu_bar():
    extending_animation()
    toggle_menu_button.config(image=close_btn_icon)
    toggle_menu_button.config(command=fold_menu_bar)

def fold_menu_bar():
    folding_animation()
    toggle_menu_button.config(image=toggle_icon)
    toggle_menu_button.config(command=extend_menu_bar)

def home_page():
    home_page_fn = tk.Frame(page_frame)
    
    lb = tk.Label(home_page_fn, text="Home Page", font=("Bold",20))
    lb.place(x=100, y=200)
    
    home_page_fn.pack(fill=tk.BOTH, expand=True)

def services_page():
    services_page_fn = tk.Frame(page_frame)
    
    lb = tk.Label(services_page_fn, text="Services Page", font=("Bold",20))
    lb.place(x=100, y=200)
    
    services_page_fn.pack(fill=tk.BOTH, expand=True)

def updates_page():
    updates_page_fn = tk.Frame(page_frame)
    
    lb = tk.Label(updates_page_fn, text="Updates Page", font=("Bold",20))
    lb.place(x=100, y=200)
    
    updates_page_fn.pack(fill=tk.BOTH, expand=True)

def contact_page():
    contact_page_fn = tk.Frame(page_frame)
    
    lb = tk.Label(contact_page_fn, text="Contact Page", font=("Bold",20))
    lb.place(x=100, y=200)
    
    contact_page_fn.pack(fill=tk.BOTH, expand=True)

def about_page():
    about_page_fn = tk.Frame(page_frame)
    
    lb = tk.Label(about_page_fn, text="About Page", font=("Bold",20))
    lb.place(x=100, y=200)
    
    about_page_fn.pack(fill=tk.BOTH, expand=True)


#page frame
page_frame = tk.Frame(root)
page_frame.place(relwidth=1.0, relheight=1.0, x=50)
home_page()

#tk frame
menu_bar_frame = tk.Frame(root, bg=menu_bar_color)

#tk button
toggle_menu_button = tk.Button(menu_bar_frame, image=toggle_icon, bg=menu_bar_color, bd=0, activebackground=menu_bar_color, 
                               command=lambda: extend_menu_bar())
toggle_menu_button.place(x=4, y=10)

#home button
home_menu_button = tk.Button(menu_bar_frame, image=home_icon, bg=menu_bar_color, bd=0, activebackground=menu_bar_color, 
                             command=lambda: switch_indicator(indicator_lb=home_button_indicator, page=home_page))
home_menu_button.place(x=9, y=130, width=30, height=40)

home_button_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
home_button_indicator.place(x=3,y=130, width=3, height=40)

home_pg_lb = tk.Label(menu_bar_frame, text="Home", bg=menu_bar_color, fg="white", font=("Bold",15), anchor=tk.W)
home_pg_lb.place(x=45, y=130, width=100, height=40)
home_pg_lb.bind("<Button-1>", lambda e: switch_indicator(indicator_lb=home_button_indicator, page=home_page))

#services button
services_menu_button = tk.Button(menu_bar_frame, image=services_icon, bg=menu_bar_color, bd=0, activebackground=menu_bar_color,
                                 command=lambda: switch_indicator(indicator_lb=services_button_indicator, page=services_page))
services_menu_button.place(x=9, y=190, width=30, height=40)

services_button_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
services_button_indicator.place(x=3,y=190, width=3, height=40)

services_pg_lb = tk.Label(menu_bar_frame, text="Services", bg=menu_bar_color, fg="white", font=("Bold",15), anchor=tk.W)
services_pg_lb.place(x=45, y=190, width=100, height=40)
services_pg_lb.bind("<Button-1>", lambda e: switch_indicator(indicator_lb=services_button_indicator, page=services_page))

#updates button
updates_menu_button = tk.Button(menu_bar_frame, image=updates_icon, bg=menu_bar_color, bd=0, activebackground=menu_bar_color,
                                command=lambda: switch_indicator(indicator_lb=updates_button_indicator, page=updates_page))
updates_menu_button.place(x=9, y=250, width=30, height=40)

updates_button_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
updates_button_indicator.place(x=3,y=250, width=3, height=40)

updates_pg_lb = tk.Label(menu_bar_frame, text="Updates", bg=menu_bar_color, fg="white", font=("Bold",15), anchor=tk.W)
updates_pg_lb.place(x=45, y=250, width=100, height=40)
updates_pg_lb.bind("<Button-1>", lambda e: switch_indicator(indicator_lb=updates_button_indicator, page=updates_page))

#contact button
contact_menu_button = tk.Button(menu_bar_frame, image=contact_icon, bg=menu_bar_color, bd=0, activebackground=menu_bar_color,
                                command=lambda: switch_indicator(indicator_lb=contact_button_indicator, page=contact_page))
contact_menu_button.place(x=9, y=310, width=30, height=40)

contact_button_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
contact_button_indicator.place(x=3,y=310, width=3, height=40)

contact_pg_lb = tk.Label(menu_bar_frame, text="Contact", bg=menu_bar_color, fg="white", font=("Bold",15), anchor=tk.W)
contact_pg_lb.place(x=45, y=310, width=100, height=40)
contact_pg_lb.bind("<Button-1>", lambda e: switch_indicator(indicator_lb=contact_button_indicator, page=contact_page))

#about button
about_menu_button = tk.Button(menu_bar_frame, image=about_icon, bg=menu_bar_color, bd=0, activebackground=menu_bar_color,
                              command=lambda: switch_indicator(indicator_lb=about_button_indicator, page=about_page))
about_menu_button.place(x=9, y=370, width=30, height=40)

about_button_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
about_button_indicator.place(x=3,y=370, width=3, height=40)

about_pg_lb = tk.Label(menu_bar_frame, text="About", bg=menu_bar_color, fg="white", font=("Bold",15), anchor=tk.W)
about_pg_lb.place(x=45, y=370, width=100, height=40)
about_pg_lb.bind("<Button-1>", lambda e: switch_indicator(indicator_lb=about_button_indicator, page=about_page))


menu_bar_frame.pack(side=tk.LEFT, fill=tk.Y, padx=3, pady=4)
menu_bar_frame.pack_propagate(flag=False)

menu_bar_frame.configure(width=45)

root.mainloop()




