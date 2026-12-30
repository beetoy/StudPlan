import customtkinter as ctk
from tkinter import messagebox
from tkinter import Tk, Canvas, Entry, Button, PhotoImage, Frame, Label
from database import authenticate_user, set_user_id
from app_navigation import show_signup, show_forgot, show_dashboard

def create_signin(master):

    # Main container frame
    main_frame = ctk.CTkFrame(master, width=1280, height=800, fg_color="#FFFFFF", border_width=1.5)
    main_frame.pack(expand=True, fill="both")
    
    # Center blue content frame
    content_frame = ctk.CTkFrame(
        main_frame, 
        fg_color="#5CA7EE", 
        corner_radius=20,
        width=600,
        height=600,
        border_width=1.5,
        border_color="#000000"
    )
    content_frame.pack(expand=True)
    content_frame.pack_propagate(False)
    
    # Title
    title_label = ctk.CTkLabel(
        content_frame, 
        text="SIGN IN", 
        font=("Montserrat", 50, "bold"),
        text_color="#FFFFFF"
    )
    title_label.pack(pady=(60, 30))
    
    # Form frame
    form_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
    form_frame.pack(expand=True, fill="both", padx=120, pady=20)
    
    # Email section
    email_label = ctk.CTkLabel(
        form_frame,
        text="EMAIL/USERNAME:",
        text_color="#FFFFFF", 
        font=("Montserrat", 20, "bold"),
        anchor="w"
    )
    email_label.pack(anchor="w", pady=(0, 8))
    
    entry_name = ctk.CTkEntry(
        form_frame,
        placeholder_text="Enter your email/username",
        height=40, 
        width=300,
        border_color="#000000",
        font=("Montserrat", 16),
        fg_color="#F8F9FA",
        text_color="#1F2937",
        corner_radius=8,
        border_width=1
    )
    entry_name.pack(fill="x", pady=(0, 25))
    entry_name.focus_set()
    
    # PIN section
    pin_label = ctk.CTkLabel(
        form_frame,
        text="PIN:", 
        text_color="#FFFFFF", 
        font=("Montserrat", 20, "bold"),
        anchor="w"
    )
    pin_label.pack(anchor="w", pady=(0, 8))
    
    entry_pin = ctk.CTkEntry(
        form_frame,
        placeholder_text="Enter your PIN",
        height=40,
        width=300,
        border_color="#000000",
        font=("Montserrat", 16),
        fg_color="#F8F9FA",
        text_color="#1F2937",
        corner_radius=8,
        border_width=1,
        show="•"
    )
    entry_pin.pack(fill="x", pady=(0, 30))

    #Variable to track visibility state
    pin_visible = [False]

    # Toggle function for show/hide
    def toggle_pin_visibility():
        pin_visible[0] = not pin_visible[0]
        if pin_visible[0]:
            entry_pin.configure(show="")
            eye_btn.configure(text="🐵")
        else:
            entry_pin.configure(show="•")
            eye_btn.configure(text="🙈")

    # Eye icon button to toggle visibility
    eye_btn = ctk.CTkButton(
        form_frame,
        text="🙈",
        width=30,
        height=30,
        font=("Arial", 20),
        command=toggle_pin_visibility,
        fg_color="#F8F9FA",
        text_color="#000000",
        hover_color="#F8F9FA",
        corner_radius=0
    )
    eye_btn.place(x=325, y=139)

    # Sign in button
    signin_btn = ctk.CTkButton(
        form_frame,
        text="Sign in",
        command=lambda: handle_signin(),
        width=200,
        height=45,
        font=("Montserrat", 18, "bold"),
        fg_color="#2563EB",
        hover_color="#1D4ED8",
        text_color="#FFFFFF",
        corner_radius=10,
        border_width=1,
        border_color="#000000"
    )
    signin_btn.pack(pady=(0, 20))
    
    # Forgot password
    forgot_label = ctk.CTkLabel(
        form_frame,
        text="Forgot Password",
        font=("Montserrat", 16, "underline"),
        text_color="#FFFFFF",
        cursor="hand2"
    )
    forgot_label.pack(pady=(0, 5))
    forgot_label.bind("<Button-1>", lambda e: show_forgot(master))
    
    forgot_underline = ctk.CTkFrame(form_frame, fg_color="#E2E8F0", height=1)
    forgot_underline.pack(fill="x", pady=(0, 10))
    
    # Sign up
    signup_container = ctk.CTkFrame(form_frame, fg_color="transparent")
    signup_container.pack(pady=(0, 20))
    
    signup_label = ctk.CTkLabel(
        signup_container,
        text="Don't have an account yet? Sign up here.",
        font=("Montserrat", 16, "italic"),
        text_color="#FFFFFF",
        cursor="hand2"
    )
    signup_label.pack(pady=(0, 5))
    signup_label.bind("<Button-1>", lambda e: show_signup(master))
    
    entry_name.bind("<Return>", lambda e: handle_signin())
    entry_pin.bind("<Return>", lambda e: handle_signin())

    def handle_signin(event=None):
        user_input = entry_name.get().strip().lower()
        pin = entry_pin.get().strip()

        if not user_input or not pin:
            messagebox.showwarning("Input Error", "All fields are required.")
            return
        
        success = authenticate_user(user_input, user_input, pin)
        if success:
            user_id = success[0]
            set_user_id(user_id)
            messagebox.showinfo("Success", "Login successful.")
            show_dashboard(master)
        else:
            messagebox.showerror("Logging in Error", "Invalid credentials.")