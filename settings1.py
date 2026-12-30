from pathlib import Path
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage, messagebox, StringVar
import customtkinter as ctk
from database import get_user_id, get_user_info, set_user_id, update_user_info, update_user_pin2, get_overdue_tasks
from app_navigation import show_signin, show_settings1, show_settings3, show_settings4, show_dashboard, show_th1, show_task_list, show_overdue_tasks


OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / "assets" / "frame2"

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)


def create_settings1(master):
    user_id = get_user_id()
    user_info = get_user_info(user_id)
    username_var = StringVar(value=user_info[0] if user_info else "")
    education_var = StringVar(value=user_info[1] if user_info else "")
    overdue_tasks = get_overdue_tasks(user_id)

    canvas = Canvas(
        master,
        bg = "#FFFFFF",
        height = 800,
        width = 1280,
        bd = 0,
        highlightthickness = 0,
        relief = "ridge"
    )

    canvas.place(x = 0, y = 0)
    canvas.create_rectangle(
        984.0,
        0.0,
        1279.0,
        800.0,
        fill="#d6edf7",
        outline="")

    canvas.create_text(
        414.0,
        44.0,
        anchor="nw",
        text="Personal Information",
        fill="#145DA0",
        font=("LeagueSpartan Bold", 48 * -1)
    )

    canvas.create_text(
        430.0,
        139.0,
        anchor="nw",
        text="Username:",
        fill="#2A274B",
        font=("Arimo Bold", 24 * -1)
    )

    canvas.create_text(
        430.0,
        202.0,
        anchor="nw",
        text="Level of Education:",
        fill="#2A274B",
        font=("Arimo Bold", 24 * -1)
    )

    canvas.create_text(
        419.7119140625,
        401.2158203125,
        anchor="nw",
        text="Change Pin",
        fill="#145DA0",
        font=("LeagueSpartan Bold", 48 * -1)
    )

    canvas.create_text(
        430.0,
        505.0,
        anchor="nw",
        text="New Pin:",
        fill="#2A274B",
        font=("Arimo Bold", 24 * -1)
    )

    canvas.create_text(
        427.0,
        578.0,
        anchor="nw",
        text="Re-enter New Pin:",
        fill="#2A274B",
        font=("Arimo Bold", 24 * -1)
    )

    button_image_1 = PhotoImage(
        file=relative_to_assets("button_1.png"))
    button_1 = Button(
        image=button_image_1,
        borderwidth=0,
        highlightthickness=0,
        relief="flat"
    )
    button_1.place(
        x=984.0,
        y=135.0,
        width=295.0,
        height=107.0
    )

    button_image_hover_1 = PhotoImage(
        file=relative_to_assets("button_hover_1.png"))

    def button_1_hover(e):
        button_1.config(
            image=button_image_hover_1
        )
    def button_1_leave(e):
        button_1.config(
            image=button_image_1
        )

    button_1.bind('<Enter>', button_1_hover)
    button_1.bind('<Leave>', button_1_leave)


    button_image_2 = PhotoImage(
        file=relative_to_assets("button_3.png"))
    button_2 = Button(
        image=button_image_2,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_settings3(master),
        relief="flat"
    )
    button_2.place(
        x=984.0,
        y=275.0,
        width=295.0,
        height=107.0
    )

    button_image_hover_2 = PhotoImage(
        file=relative_to_assets("button_hover_3.png"))

    def button_2_hover(e):
        button_2.config(
            image=button_image_hover_2
        )
    def button_2_leave(e):
        button_2.config(
            image=button_image_2
        )

    button_2.bind('<Enter>', button_2_hover)
    button_2.bind('<Leave>', button_2_leave)


    button_image_3 = PhotoImage(
        file=relative_to_assets("button_4.png"))
    button_3 = Button(
        image=button_image_3,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_settings4(master),
        relief="flat"
    )
    button_3.place(
        x=984.0,
        y=415.0,
        width=295.0,
        height=107.0
    )

    button_image_hover_3 = PhotoImage(
        file=relative_to_assets("button_hover_4.png"))

    def button_3_hover(e):
        button_3.config(
            image=button_image_hover_3
        )
    def button_3_leave(e):
        button_3.config(
            image=button_image_3
        )

    button_3.bind('<Enter>', button_3_hover)
    button_3.bind('<Leave>', button_3_leave)

    entry_1 = ctk.CTkEntry(
        master,
        width=250,
        height=32,
        placeholder_text="Username...",
        fg_color="#D9D9D9",
        text_color="#000716",
        corner_radius=6,
        textvariable=username_var
    )
    entry_1.place(x=671.0, y=136.0)

    entry_2 = ctk.CTkEntry(
        master,
        width=250,
        height=32,
        placeholder_text="Level of Education",
        fg_color="#D9D9D9",
        text_color="#000716",
        corner_radius=6,
        textvariable=education_var
    )
    entry_2.place(x=671.0, y=200.0)

    entry_3 = ctk.CTkEntry(
        master,
        width=250,
        height=32,
        placeholder_text="Pin",
        fg_color="#D9D9D9",
        text_color="#000716",
        corner_radius=6
    )
    entry_3.place(x=671.0, y=502.0)

    entry_4 = ctk.CTkEntry(
        master,
        width=250,
        height=32,
        placeholder_text="Re-enter new pin",
        fg_color="#D9D9D9",
        text_color="#000716",
        corner_radius=6
    )
    entry_4.place(x=671.0, y=575.0)

    canvas.create_rectangle(
        0.0,
        0.0,
        371.0,
        800.0,
        fill="#D8E7F7",
        outline="")

    master.image_image_1 = PhotoImage(
        file=relative_to_assets("image_1.png"))
    canvas.create_image(
        185.0,
        84.0,
        image=master.image_image_1
    )

    button_image_5 = PhotoImage(
        file=relative_to_assets("button_5.png"))
    button_5 = Button(
        image=button_image_5,
        borderwidth=0,
        highlightthickness=0,
        command =lambda: show_dashboard(master),
        relief="flat"
    )
    button_5.place(
        x=0.0,
        y=168.0,
        width=371.0,
        height=64.0
    )

    button_image_hover_5 = PhotoImage(
        file=relative_to_assets("button_hover_5.png"))

    def button_5_hover(e):
        button_5.config(
            image=button_image_hover_5
        )
    def button_5_leave(e):
        button_5.config(
            image=button_image_5
        )

    button_5.bind('<Enter>', button_5_hover)
    button_5.bind('<Leave>', button_5_leave)


    button_image_6 = PhotoImage(
        file=relative_to_assets("button_6.png"))
    button_6 = Button(
        image=button_image_6,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_task_list(master),
        relief="flat"
    )
    button_6.place(
        x=0.0,
        y=265.0,
        width=371.0,
        height=64.0
    )

    button_image_hover_6 = PhotoImage(
        file=relative_to_assets("button_hover_6.png"))

    def button_6_hover(e):
        button_6.config(
            image=button_image_hover_6
        )
    def button_6_leave(e):
        button_6.config(
            image=button_image_6
        )

    button_6.bind('<Enter>', button_6_hover)
    button_6.bind('<Leave>', button_6_leave)


    button_image_7 = PhotoImage(
        file=relative_to_assets("button_7.png"))
    button_7 = Button(
        image=button_image_7,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_th1(master),
        relief="flat"
    )
    button_7.place(
        x=0.0,
        y=353.0,
        width=371.0,
        height=64.0
    )

    button_image_hover_7 = PhotoImage(
        file=relative_to_assets("button_hover_7.png"))

    def button_7_hover(e):
        button_7.config(
            image=button_image_hover_7
        )
    def button_7_leave(e):
        button_7.config(
            image=button_image_7
        )

    button_7.bind('<Enter>', button_7_hover)
    button_7.bind('<Leave>', button_7_leave)


    button_image_8 = PhotoImage(
        file=relative_to_assets("button_8.png"))
    button_8 = Button(
        image=button_image_8,
        borderwidth=0,
        highlightthickness=0,
        relief="flat"
    )
    button_8.place(
        x=0.0,
        y=445.0,
        width=371.0,
        height=64.0
    )

    button_image_hover_8 = PhotoImage(
        file=relative_to_assets("button_hover_8.png"))

    def button_8_hover(e):
        button_8.config(
            image=button_image_hover_8
        )
    def button_8_leave(e):
        button_8.config(
            image=button_image_8
        )

    button_8.bind('<Enter>', button_8_hover)
    button_8.bind('<Leave>', button_8_leave)

    #Entry fields for personal info is read-only by default ---
    for entry in [entry_1, entry_2]:
        entry.configure(state='readonly')

    #Personal Information Edit/Save logic ---
    def enable_edit():
        for entry in [entry_1, entry_2]:
            entry.configure(state='normal')
        personal_info_save_btn.configure(state="normal")
        personal_info_edit_btn.configure(state='disabled')

    def save_info():
        username = entry_1.get().strip().lower()
        educ = entry_2.get()

        if not username:
            messagebox.showerror("Error", "Username cannot be empty")
            return
        
        success, message = update_user_info(user_id, username, educ)

        if success:
            for entry in [entry_1, entry_2]:
                entry.configure(state='readonly')
            personal_info_save_btn.configure(state="disabled")
            personal_info_edit_btn.configure(state='normal')

            messagebox.showinfo("Success", message)
            show_settings1(master)
        else:
            messagebox.showerror("Update Failed", message)

    personal_info_edit_btn = ctk.CTkButton(
        master,
        text="Edit",
        font=("Arimo Bold", 16),
        fg_color="#145DA0",
        text_color="white",
        command=enable_edit,
        width=100,
        height=36
    )
    personal_info_edit_btn.place(x=690, y=260)

    personal_info_save_btn = ctk.CTkButton(
        master,
        text="Save",
        font=("Arimo Bold", 16),
        fg_color="#2A274B",
        text_color="white",
        command=save_info,
        state='disabled',
        width=100,
        height=36
    )
    personal_info_save_btn.place(x=810, y=260)

    #Changing pin function/logic
    def save_pin():
        new_pin = entry_3.get().strip()
        confirm_pin = entry_4.get().strip()
        if not new_pin or not confirm_pin:
            messagebox.showerror("Error", "Please fill in all fields!")
            return
        if len(new_pin) != 4 or not new_pin.isdigit():
            messagebox.showerror("Input Error", "PIN must be exactly 4 digits.")
            return
        if new_pin == confirm_pin:
            success = update_user_pin2(user_id, new_pin)
            if success:
                messagebox.showinfo("Success", "Pin successfully changed!")
                # Clear both entry fields
                entry_3.delete(0, 'end')
                entry_4.delete(0, 'end')

                pin_save_btn.configure(state="disabled")
                
                show_settings1(master)
            else:
                messagebox.showerror("Update Failed", "update failed.")
        else:
            messagebox.showerror("Error", "Pins do not match!")
            return

    def validate_pin_entries(*args):
        pin = entry_3.get().strip()
        confirm_pin = entry_4.get().strip()

        if pin and confirm_pin and pin.isdigit() and confirm_pin.isdigit():
            pin_save_btn.configure(state="normal")
        else:
            pin_save_btn.configure(state="disabled")

    entry_3.configure(state='normal')
    entry_4.configure(state='normal')

    entry_3.bind("<KeyRelease>", validate_pin_entries)
    entry_4.bind("<KeyRelease>", validate_pin_entries)

    pin_save_btn = ctk.CTkButton(
        master,
        text="Change Pin",
        font=("Arimo Bold", 16),
        fg_color="#2A274B",
        text_color="white",
        command=save_pin,
        state='disabled',
        width=100,
        height=40
    )
    pin_save_btn.place(x=750, y=630)

    def on_logout_click(master):
        confirm = messagebox.askyesno("Confirm Logout", "Are you sure you want to log out?")
        if confirm:
            set_user_id(0)
            show_signin(master)

    logout_btn = ctk.CTkButton(
        master,
        text="LOG OUT",
        font=("Arimo Bold", 20),
        fg_color="#B22222",
        text_color="white",
        command=lambda: on_logout_click(master),
        width=200,
        height=45
    )
    logout_btn.place(x=580, y=720)

    overdue_tasks = get_overdue_tasks(user_id)

    if len(overdue_tasks) > 0:
        overdue_button = ctk.CTkButton(
            master,
            text=f"You have {len(overdue_tasks)} Overdue Task(s)!",
            fg_color="#FF4444",
            hover_color="#FF6666",
            text_color="white",
            font=("Arial", 16, "bold"),
            width=280,
            height=45,
            command=lambda: show_overdue_tasks(master)
        )
        overdue_button.place(x=40, y=700)
    else:
        pass # No button shown if no overdue tasks