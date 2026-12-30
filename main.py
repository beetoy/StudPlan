import tkinter as tk
import customtkinter as ctk 
from app_navigation import show_signin

def center_window(win, width, height):
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    win.geometry(f"{width}x{height}+{x}+{y}")

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

root = tk.Tk()
root.title("STUDPLAN")
root.configure(bg="#FFFFFF")
root.resizable(False, False)
center_window(root, 1280, 800)
show_signin(root)
root.mainloop()