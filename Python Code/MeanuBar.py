import tkinter as tk
import subprocess
import psutil

# Variables for styling
bg_menubar = '#fcfcfc'
fg_menubar = 'BLACK'
active_bg_menubar = '#dedede'
active_fg_menubar = 'BLACK'
bg_menus = '#f3f4f5'
fg_menus = 'BLACK'
active_bg_menus = '#bcdff2'
active_fg_menus = 'BLACK'
bg_app = '#1f1f1f'

def open_new_file():
    if is_process_running("AnalogClock.py"):
        print("File is already opened...")
    else:
        prog = subprocess.Popen(["Python","F:\\Python Code\\AnalogClock.py"])
        print("Opening File....")

def is_process_running(script_name):
    # Check if a specific Python script is running
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        # Check for python processes running the script
        if 'python' in proc.info['name'].lower():
            if any(script_name in cmd for cmd in proc.info['cmdline']):
                return True
    return False

# Function to create the menu bar
def create_menubar(root):
    menubar = tk.Menu(root)

    # Configure the menu bar
    root.config(menu=menubar)

    # Creating file menu
    file_menu = tk.Menu(menubar)
    menubar.add_cascade(menu=file_menu, label="File")
    file_menu.add_command(label="Open New File", command=open_new_file)
    file_menu.add_command(label="Exit")
    
    #Creating edit menu
    edit_menu = tk.Menu(menubar)
    menubar.add_cascade(menu=edit_menu, label="Edit")
    
    #Creating view menu
    view_menu = tk.Menu(menubar)
    menubar.add_cascade(menu=view_menu, label="View")
    
    #Creating help menu
    help_menu = tk.Menu(menubar)
    menubar.add_cascade(menu=help_menu, label="Help")

# Function to add items to the 'Go' menu

#     go_menu.add_separator()
#     go_switch_editor_menu = tk.Menu(go_menu)

#     go_menu.add_cascade(menu=go_switch_editor_menu, label="Switch Editor")

#     go_switch_editor_menu.add_command(label="Next Editor")
#     go_switch_editor_menu.add_command(label="Previous Editor")
#     go_switch_editor_menu.add_separator()
#     go_switch_editor_menu.add_command(label="Next Used Editor")

# Main part of the program
root = tk.Tk()
root.title("My App")
root.geometry("700x500")

# Configure root window
root.configure(bg=bg_app)
root.option_add("*tearOff", tk.FALSE)

# Create the main frame
main_frame = tk.Frame(root, bg=bg_app)
main_frame.pack(fill=tk.BOTH, expand=True)
main_frame.columnconfigure(0, weight=1)
main_frame.rowconfigure(0, weight=1)

# Create the menu bar
create_menubar(root)

# Start the main loop
root.mainloop()
