import random   #FOR SMTP
import customtkinter as ctk
from tkinter import Tk, Canvas, Entry, Text, messagebox
from database import update_user_pin, send_otp_email
from app_navigation import show_signin

def create_forgot(master):

    bg_frame = ctk.CTkFrame(master, width=1280, height=800, fg_color="#FFFFFF")
    bg_frame.place(x=0, y=0)

    form_frame = ctk.CTkFrame(master, fg_color="#5CA7EE", width=600, height=600, corner_radius=20, border_width=1.5, border_color="#000000")
    form_frame.place(relx=0.5, rely=0.5, anchor="center")

    # Title
    ctk.CTkLabel(form_frame, text="FORGOT PASSWORD", font=("Montserrat", 35, "bold"), text_color="white").place(x=120, y=60)
    
    # Email
    ctk.CTkLabel(form_frame, text="EMAIL:", text_color="#FFFFFF", font=("Montserrat", 20, "bold")).place(x=70, y=180)
    entry_email = ctk.CTkEntry(form_frame, width=300, font=("Montserrat", 16), placeholder_text="Enter your email...", border_color="#000000", border_width=1)
    entry_email.place(x=230, y=180)

    # OTP
    ctk.CTkLabel(form_frame, text="OTP:", text_color="#F2F2F2", font=("Montserrat", 20, "bold")).place(x=70, y=250)
    entry_otp = ctk.CTkEntry(form_frame, width=300, font=("Montserrat", 16), placeholder_text="Enter the OTP...", border_color="#000000", border_width=1)
    entry_otp.place(x=230, y=250)
    
    # New PIN
    ctk.CTkLabel(form_frame, text="NEW PIN:", text_color="#F2F2F2", font=("Montserrat", 20, "bold")).place(x=70, y=320)
    entry_newpin = ctk.CTkEntry(form_frame, width=300, font=("Montserrat", 16), placeholder_text="Enter your new pin", border_color="#000000", border_width=1)
    entry_newpin.place(x=230, y=320)

    sent_otp = {"value": None, "sent": False}

    def handle_forgot():
        email = entry_email.get().strip().lower()
        otp = entry_otp.get().strip()
        newpin = entry_newpin.get().strip()

        if not email:
            messagebox.showwarning("Missing Info", "Please enter your email.")
            return

        #Send OTP
        if not sent_otp["sent"]:
            generated_otp = str(random.randint(10000, 99999))
            sent_otp["value"] = generated_otp
            sent_otp["sent"] = True

            if send_otp_email(email, generated_otp):
                messagebox.showinfo("OTP Sent", f"An OTP has been sent to {email}.")
            else:
                sent_otp["sent"] = False
                messagebox.showerror("Error", "Failed to send OTP. Please try again.")
            return

        #Verify OTP and reset PIN
        if not otp or not newpin:
            messagebox.showwarning("Missing Info", "Please enter the OTP and new PIN.")
            return

        if otp != sent_otp.get("value"):
            messagebox.showerror("Invalid OTP", "The OTP you entered is incorrect.")
            return
        
        if len(newpin) != 4 or not newpin.isdigit():
            messagebox.showerror("Input Error", "PIN must be exactly 4 digits.")
            return
        
        if update_user_pin(email, newpin):
            messagebox.showinfo("Success", "Password reset completed.")
            show_signin(master)
        else:
            messagebox.showerror("Error", "Failed to reset password. Please try again.")

    # Submit button
    forgot_btn = ctk.CTkButton(
        form_frame,
        text="Submit",
        command=handle_forgot,
        width=200,
        height=45,
        font=("Montserrat", 18, "bold"),
        fg_color="#2563EB",
        text_color="#FFFFFF",
        hover_color="#1D4ED8",
        border_width=1,
        corner_radius=8
    )
    forgot_btn.place(x=200, y=430)

    # Login redirect
    login_label = ctk.CTkLabel(form_frame, text="Remembered your password? Log in here.",
                               font=("Montserrat", 16, "underline"),
                               text_color="#FFFFFF", cursor="hand2")
    login_label.place(x=155, y=490)
    login_label.bind("<Button-1>", lambda e: show_signin(master))