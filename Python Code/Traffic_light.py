import tkinter as tk
import time

root = tk.Tk()
root.title("Traffic Lights")
root.geometry("400x600")
root.resizable(False, False)

counter = 11

canvas = tk.Canvas(root, width=400, height=600, bg="#3399ff")
canvas.pack()

canvas.create_rectangle(120,100,290,480, fill="#808080", width=2)

lbl = tk.Label(canvas, font=("times",30,"bold"), bg="white")
lbl.place(x=40,y=200,width=50,height=50)

def draw_circles():
    red = canvas.create_oval(150,130,260,220, fill="black")
    orange = canvas.create_oval(150,240,260,330, fill="black")
    green = canvas.create_oval(150,350,260,440, fill="black")

def count():
    global counter
    counter -= 1
    if counter < 0:
        counter = 11
        return
    lbl.config(text=str(counter))
    lbl.after(1000,count)

draw_circles()


while True:

    green1 = canvas.create_oval(150,350,260,440, fill="green")
    canvas.after(3000)
    canvas.delete(green1)
    
    orange1 = canvas.create_oval(150,240,260,330, fill="orange")
    canvas.after(3000)
    canvas.delete(orange1)
    
    red1 = canvas.create_oval(150,130,260,220, fill="red")
    canvas.after(3000)
    canvas.delete(red1)

    root.mainloop()










