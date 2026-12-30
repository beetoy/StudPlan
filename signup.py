import customtkinter as ctk
from tkinter import messagebox
from database import register_user, validate_email
from app_navigation import show_signin

def create_signup(master):
    
    bg_frame = ctk.CTkFrame(master, width=1280, height=800, fg_color="#FFFFFF")
    bg_frame.place(x=0, y=0)

    form_frame = ctk.CTkFrame(master, width=600, height=600, corner_radius=20, fg_color="#5CA7EE", border_width=1.5, border_color="#000000")
    form_frame.place(relx=0.5, rely=0.5, anchor="center")

    #TITLE
    title_label = ctk.CTkLabel(form_frame, text="SIGN UP", font=("Montserrat", 50, "bold"), text_color="#FFFFFF")
    title_label.place(x=200, y=60)

    #NAME
    name_label = ctk.CTkLabel(form_frame, text="USERNAME:", text_color="#FFFFFF", font=("Montserrat", 20, "bold"))
    name_label.place(x=65, y=180)

    entry_name = ctk.CTkEntry(form_frame, width=300, height=35, font=("Montserrat", 16), placeholder_text="Enter your username", border_color="#000000", border_width=1)
    entry_name.place(x=230, y=180)
    entry_name.focus_set()

    #EMAIL
    email_label = ctk.CTkLabel(form_frame, text="EMAIL:", text_color="#FFFFFF", font=("Montserrat", 20, "bold"))
    email_label.place(x=65, y=230)

    entry_email = ctk.CTkEntry(form_frame, width=300, height=35, font=("Montserrat", 16), placeholder_text="Enter your email", border_color="#000000", border_width=1)
    entry_email.place(x=230, y=230)

    #PIN
    pin_label = ctk.CTkLabel(form_frame, text="PIN:", text_color="#FFFFFF", font=("Montserrat", 20, "bold"))
    pin_label.place(x=65, y=280)

    entry_pin = ctk.CTkEntry(form_frame, width=300, height=35, font=("Montserrat", 16), placeholder_text="4-digit PIN", border_color="#000000", border_width=1, show="•")
    entry_pin.place(x=230, y=280)

    #CONFIRM PIN
    repin_label = ctk.CTkLabel(form_frame, text="CONFIRM PIN:", text_color="#FFFFFF", font=("Montserrat", 18, "bold"))
    repin_label.place(x=65, y=330)

    entry_repin = ctk.CTkEntry(form_frame, width=300, height=35, font=("Montserrat", 16), placeholder_text="Re-enter PIN", border_color="#000000", border_width=1, show="•")
    entry_repin.place(x=230, y=330)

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

    def toggle_pin_visibility2():
        pin_visible[0] = not pin_visible[0]
        if pin_visible[0]:
            entry_repin.configure(show="")
            eye_btn2.configure(text="🐵")
        else:
            entry_repin.configure(show="•")
            eye_btn2.configure(text="🙈")

    # Eye icon button to toggle visibility
    eye_btn = ctk.CTkButton(
        form_frame,
        text="🙈",
        width=28,
        height=28,
        font=("Arial", 18),
        command=toggle_pin_visibility,
        fg_color="#F8F9FA",
        text_color="#000000",
        hover_color="#F8F9FA",
        corner_radius=0
    )
    eye_btn.place(x=500, y=283)

    eye_btn2 = ctk.CTkButton(
        form_frame,
        text="🙈",
        width=28,
        height=28,
        font=("Arial", 18),
        command=toggle_pin_visibility2,
        fg_color="#F8F9FA",
        text_color="#000000",
        hover_color="#F8F9FA",
        corner_radius=0
    )
    eye_btn2.place(x=500, y=333)

    # Sign Up Handler
    # Sign Up Button
    signup_button = ctk.CTkButton(
        form_frame,
        text="Sign Up",
        command=lambda: handle_signup(),
        width=200,
        height=45,
        font=("Montserrat", 18, "bold"),
        fg_color="#2563EB",
        hover_color="#1D4ED8",
        text_color="#FFFFFF",
        border_width=1,
        corner_radius=8
    )
    signup_button.place(x=200, y=430)

    # Login Label
    login_label = ctk.CTkLabel(
        form_frame,
        text="Already Registered? Log in here.",
        font=("Montserrat", 16, "underline"),
        text_color="white",
        cursor="hand2"
    )
    login_label.place(x=185, y=490)
    login_label.bind("<Button-1>", lambda e: show_signin(master))

    # Bind enter key
    entry_email.bind("<Return>", lambda e: handle_signup())
    entry_pin.bind("<Return>", lambda e: handle_signup())
    entry_repin.bind("<Return>", lambda e: handle_signup())

    # Sign Up Handler
    def handle_signup(event=None):
        username = entry_name.get().strip().lower()
        email = entry_email.get().strip().lower()
        pin = entry_pin.get().strip()
        repin = entry_repin.get().strip()

        if not email or not pin or not repin or not username:
            messagebox.showwarning("Input Error", "All fields are required.")
            return
        if not validate_email(email):
            messagebox.showerror("Invalid Email", "Please enter a valid email address.")
            return
        if len(pin) != 4 or not pin.isdigit():
            messagebox.showerror("Input Error", "PIN must be exactly 4 digits.")
            return
        if pin != repin:
            messagebox.showerror("PIN Mismatch", "PIN and confirmation do not match.")
            return

        success, message = register_user(email, pin, username)
        if success:
            messagebox.showinfo("Success", message)
            show_signin(master)
        else:
            messagebox.showerror("Registration Error", message)