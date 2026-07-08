import subprocess

def open_program_file():
    file1 = subprocess.Popen(["Python","AnalogClock.py"])
    
open_program_file()

def close_program_file(file1):
    file1.terminate()
        













