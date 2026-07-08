import tkinter as tk
import math
from time import strftime

window = tk.Tk()
window.geometry("400x400")
window.title("ANALOG CLOCK")
window.resizable(False,False)

def time():
    hours = int(strftime("%I"))
    minutes = int(strftime("%M"))
    seconds = int(strftime("%S"))
    
    canvas.create_oval(200-radius ,200-radius, 200+radius, 200+radius, outline="white", width=2, fill="white")
    
    seconds_x = seconds_hand_len * math.sin(math.radians(seconds * 6)) + center_x
    seconds_y = -1 * seconds_hand_len * math.cos(math.radians(seconds * 6)) + center_y
    canvas.coords(seconds_hand, center_x, center_y, seconds_x, seconds_y)
    
    minutes_x = minutes_hand_len * math.sin(math.radians(minutes * 6)) + center_x
    minutes_y = -1 * minutes_hand_len * math.cos(math.radians(minutes * 6)) + center_y
    canvas.coords(minutes_hand, center_x, center_y, minutes_x, minutes_y)
    
    hours_x = hours_hand_len * math.sin(math.radians(hours * 30)) + center_x
    hours_y = -1 * hours_hand_len * math.cos(math.radians(hours * 30)) + center_y
    canvas.coords(hours_hand, center_x, center_y, hours_x, hours_y)
    
    window.after(1000, time)

#draw canvas
canvas = tk.Canvas(window,width="400",height="400",bg="black")
canvas.pack(expand=True,fill="both")

bg = tk.PhotoImage(file="analog_clock.png")
canvas.create_image(200,200,image=bg)

#canvas coordinates
center_x = 200
center_y = 200
seconds_hand_len = 130
minutes_hand_len = 95
hours_hand_len = 60

radius = 5

#draw clock hands
seconds_hand = canvas.create_line(200, 200, 200 + seconds_hand_len, 200 + seconds_hand_len, width="2", fill="red")
minutes_hand = canvas.create_line(200, 200, 200 + minutes_hand_len, 200 + minutes_hand_len, width="4", fill="white")
hours_hand = canvas.create_line(200, 200, 200 + hours_hand_len, 200 + hours_hand_len, width="4", fill="white")

time()

window.mainloop()
    




    
 
















