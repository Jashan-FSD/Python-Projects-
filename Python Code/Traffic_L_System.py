import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Traffic Lights")
root.geometry("1300x700")
root.config(bg="#0080ff")

#canvas
canvas = tk.Canvas(root, height=900, width=1600 ,bg="White")
canvas.pack()

#background image
image_bg = Image.open("Images/RoadNew.jpg")
image_resized = image_bg.resize((1600,900))
photo_bg = ImageTk.PhotoImage(image_resized)
image_label_bg = canvas.create_image(0, 0, anchor="nw", image=photo_bg)

#counter label
label = tk.Label(canvas, font=("times",30,"bold"), bg="black", fg="red")
label.place(x=110+(900),y=120, width=80, height=40)

#traffic light 
canvas.create_rectangle(110+(900),190,190+(900),450, fill="#1a1a1a", width=2)
canvas.create_rectangle(140+(900),450,160+(900),630, fill="#333333", width=2)
canvas.create_rectangle(140+(900),160,160+(900),190, fill="#333333", width=2)
canvas.create_rectangle(1010,120,1090,160, width=2)

#car image
image_car = Image.open("Images/CarNew.png")
image_resized = image_car.resize((400,400))
photo_car = ImageTk.PhotoImage(image_resized)
image_label_car = canvas.create_image(850, 600,image=photo_car)
  
#moving car
def move_image():
    current_x = canvas.coords(image_label_car)[0]  # Get the current x coordinate of the image
    
    new_x = current_x + 15  # Move the image 5 pixels to the right
    
    if new_x == 845:
        canvas.coords(image_label_car, 850, 600)
        return

    if new_x > 1800:  # If the image moves out of the window, reset to start position
        new_x = -1000 # Reset to the left side of the window
        canvas.coords(image_label_car, new_x, 600)
    
    # Move the image to the new position
    canvas.coords(image_label_car, new_x, 600)
    
    # Call move_image again after 50ms to continue the movement
    root.after(40, move_image)

counter = 20

def count_time():
    global counter
    counter = counter - 1
    if counter < 0:
        counter = 20
    else:
        label.config(text=str(counter))
        label.after(1000,count_time)

red_light = canvas.create_oval(120+(900),210,180+(900),270, fill="#cccccc", width=2)
yellow_light = canvas.create_oval(120+(900),290,180+(900),350, fill="#cccccc", width=2)
green_light = canvas.create_oval(120+(900),370,180+(900),430, fill="#cccccc", width=2)

# Total cycle time in milliseconds (60 seconds)
#cycle_time = 60000  # 60 seconds = 60000 milliseconds

# Proportions of time for each light
red_time = 5000  # Green light on for 30 seconds
yellow_time_f = 7000  # First Yellow light on for 5 seconds
green_time = 12000  # Red light on for 30 seconds
yellow_time_s = 14000  # Second Yellow light on for 5 seconds

#count_time() #ff4000

def change_light(color):
    """Change the traffic light color."""
    # Turn off all lights
    canvas.itemconfig(green_light, fill="#cccccc")
    canvas.itemconfig(yellow_light, fill="#cccccc")
    canvas.itemconfig(red_light, fill="#cccccc")
    
    # Turn on the appropriate light
    if color == "red":
        canvas.itemconfig(red_light, fill="red")
        count_time()
    elif color == "yellow":
        canvas.itemconfig(yellow_light, fill="yellow")
    elif color == "green":
        canvas.itemconfig(green_light, fill="green")
        move_image()
        count_time()

def main():
    change_light("red")  # Turn on red light
    root.after(red_time, change_light, "yellow")  # Change to green after 30 seconds
    root.after(yellow_time_f, change_light, "green")# Change to yellow after 35 seconds
    root.after(green_time, change_light, "yellow")  # Change to yellow after 60 seconds
    root.after(yellow_time_s, main)

# Start the cycle when the program runs
main()

# Run the Tkinter main loop
root.mainloop()

























