from pathlib import Path
import sqlite3
from datetime import datetime
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage, StringVar, Frame, Scrollbar, messagebox
from reminder import schedule_reminders
from database import save_task as save_to_database, get_user_id, get_overdue_tasks
from app_navigation import show_dashboard, show_th1, show_settings1, show_task_list, show_overdue_tasks
import customtkinter as ctk
from tkcalendar import Calendar
import tkinter as tk
import tkinter.ttk as ttk


OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / "assets" / "frame8"


def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)


def create_tc2(master, task_id=None):
        user_id = get_user_id()
        overdue_tasks = get_overdue_tasks(user_id)

        # Variables for form fields
        title_var = StringVar()
        description_var = StringVar()
        due_date_var = StringVar()
        priority_var = StringVar()
        reminder_var = StringVar()
        checklist_items = []
        checklist_vars = []  # For storing checkbox variables
        checklist_item_frames = []  # Store frames for checklist items

        # Priority options
        priority_options = ["None", "Urgent", "Important", "Minimal"]
        priority_var.set(priority_options[0])

        # Reminder options
        reminder_options = ["None",
                            "1 min", "2 min", "5 min", "10 min", "15 min", "20 min", "25 min",
                            "30 min", "35 min", "40 min", "45 min", "50 min",
                            "1 hour", "2 hours", "4 hours", "6 hours", "8 hours", "10 hours", "12 hours"
                        ]
        reminder_var.set(reminder_options[0])


        def add_checklist_item():
            text_var = StringVar()
            checklist_items.append(text_var)
            item_frame = Frame(scrollable_frame)
            item_frame.pack(fill="x", padx=5, pady=5)
            entry = Entry(
                item_frame,
                textvariable=text_var,
                bg="#FFFFFF",
                fg="#000716",
                font=("LeagueSpartan", 14),
                width=62,
            )
            entry.pack(side="left", fill="x", expand=True)
            checklist_item_frames.append((item_frame, text_var))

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
        canvas.create_text(
            650.0,
            36.0,
            anchor="nw",
            text="ADD NEW TASK",
            fill="#145DA0",
            font=("LeagueSpartan Bold", 45 * -1)
        )

        # Checklist
        canvas.create_text(
            432.0,
            435.0,
            anchor="nw",
            text="Checklist Item:",
            fill="#145DA0",
            font=("LeagueSpartan SemiBold", 32 * -1)
        )

        # Task Title
        canvas.create_text(
            530,
            120.0,
            anchor="nw",
            text="Title:",
            fill="#145DA0",
            font=("LeagueSpartan SemiBold", 32 * -1)
        )
        entry_1 = ctk.CTkEntry(
            master=master,
            width=585,
            placeholder_text="Title...",
            height=54,
            fg_color="#FFFFFF",
            text_color="#000000",
            font=("LeagueSpartan", 20),
            corner_radius=8,
            border_width=1.5,
            border_color="#000000",
            textvariable=title_var
        )
        entry_1.place(
            x=620.0,
            y=112.0
        )

        # Description
        canvas.create_text(
            432.0,
            180.0,
            anchor="nw",
            text="Description:",
            fill="#145DA0",
            font=("LeagueSpartan SemiBold", 32 * -1)
        )

        def limit_description_length(*args):
            value = description_var.get()
            if len(value) > 350:
                messagebox.showwarning("Limit Reached", "Description is limited to 300 characters only.")
                description_var.set(value[:350])
        description_var.trace_add("write", limit_description_length)

        entry_2 = ctk.CTkEntry(
            master,
            width=585,
            height=54,
            fg_color="#FFFFFF",
            text_color="#000000",
            font=("LeagueSpartan", 20),
            corner_radius=8,
            border_width=1.5,
            border_color="#000000",
            textvariable=description_var
        )
        entry_2.place(
            x=620.0,
            y=176.0
        )

        # Due Date
        canvas.create_text(
            455.0,
            246.0,
            anchor="nw",
            text="Due Date:",
            fill="#145DA0",
            font=("LeagueSpartan SemiBold", 32 * -1)
        )

        def show_calendar():
            top = tk.Toplevel(master)
            top.title("Select Date and Time")
            top.grab_set()

            # Default values
            selected_date = datetime.now()
            selected_hour = 12
            selected_minute = 0
            selected_ampm = "AM"

            # If due_date_var has a value, parse it
            if due_date_var.get():
                try:
                    selected_date = datetime.strptime(due_date_var.get(), "%Y-%m-%d %I:%M %p")
                    selected_hour = selected_date.strftime("%I")  # 12-hour format, zero-padded
                    selected_minute = selected_date.strftime("%M")
                    selected_ampm = selected_date.strftime("%p")
                except Exception:
                    pass

            # Calendar widget
            cal = Calendar(
                top,
                selectmode='day',
                date_pattern='yyyy-mm-dd',
                font=("LeagueSpartan", 18),
                background="#145DA0",
                foreground="#FFFFFF",
                selectbackground="#2E86C1",
                selectforeground="#FFFFFF"
            )
            cal.pack(padx=20, pady=20, ipadx=20, ipady=10)

            # Set calendar to selected date
            cal.selection_set(selected_date.strftime("%Y-%m-%d"))

            time_frame = Frame(top)
            time_frame.pack(padx=10, pady=10)

            hour_var = StringVar(value=str(int(selected_hour)))
            minute_var = StringVar(value=selected_minute)
            ampm_var = StringVar(value=selected_ampm)

            def validate_minute(new_value):
                if new_value == "":
                    return True
                try:
                    value = int(new_value)
                    return 0 <= value <= 59
                except ValueError:
                    return False

            vcmd = (top.register(validate_minute), '%P')

            ttk.Label(time_frame, text="Hour:", font=("LeagueSpartan", 14)).pack(side=tk.LEFT)
            ttk.Spinbox(time_frame, from_=1, to=12, width=5, textvariable=hour_var, font=("LeagueSpartan", 14)).pack(side=tk.LEFT, padx=5)
            ttk.Label(time_frame, text="Minute:", font=("LeagueSpartan", 14)).pack(side=tk.LEFT)
            ttk.Spinbox(time_frame, from_=0, to=59, width=5, textvariable=minute_var, font=("LeagueSpartan", 14), format="%02.0f", validate='key', validatecommand=vcmd).pack(side=tk.LEFT, padx=5)
            ampm_menu = ttk.OptionMenu(time_frame, ampm_var, ampm_var.get(), "AM", "PM")
            ampm_menu.config(width=3)
            ampm_menu.pack(side=tk.LEFT, padx=5)

            def set_datetime():
                date = cal.get_date()
                hour = int(hour_var.get())
                minute = int(minute_var.get())
                ampm = ampm_var.get()
                if ampm == "PM" and hour != 12:
                    hour += 12
                if ampm == "AM" and hour == 12:
                    hour = 0
                dt = datetime.strptime(f"{date} {hour:02d}:{minute:02d}", "%Y-%m-%d %H:%M")
                formatted_datetime = dt.strftime("%Y-%m-%d %I:%M %p")
                due_date_var.set(formatted_datetime)
                top.destroy()

            ttk.Button(top, text="OK", command=set_datetime, style="Accent.TButton", width=10).pack(pady=15)


        # Create entry for due date display
        due_date_entry = ctk.CTkEntry(
            master,
            width=585,
            height=54,
            fg_color="#E4E4E4",
            text_color="#000000",
            font=("LeagueSpartan", 20),
            corner_radius=8,
            border_width=2,
            border_color="#000000",
            textvariable=due_date_var,
        )
        due_date_entry.place(
            x=620.0,
            y=240.0
        )
        # Make the entry clickable to show calendar
        due_date_entry.bind('<Button-1>', lambda e: show_calendar())

        # Priority
        canvas.create_text(
            490.0,
            315.0,
            anchor="nw",
            text="Priority:",
            fill="#145DA0",
            font=("LeagueSpartan SemiBold", 32 * -1)
        )

        # Reminder
        canvas.create_text(
            450.0,
            380.0,
            anchor="nw",
            text="Reminder:",
            fill="#145DA0",
            font=("LeagueSpartan SemiBold", 32 * -1)
        )

        #SIDEBAR
        canvas.create_rectangle(
            0.0,
            0.0,
            375.0,
            807.0,
            fill="#D8E7F7",
            outline="")

        image_image_1 = PhotoImage(
            file=relative_to_assets("image_1.png"))
        image_1 = canvas.create_image(
            189.0,
            91.0,
            image=image_image_1
        )

        button_image_3 = PhotoImage(
            file=relative_to_assets("button_3.png"))
        button_3 = Button(
            image=button_image_3,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: show_dashboard(master),
            relief="flat"
        )
        button_3.place(
            x=0.0,
            y=168.0,
            width=371.0,
            height=64.0
        )

        button_image_hover_3 = PhotoImage(
            file=relative_to_assets("button_hover_1.png"))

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


        button_image_4 = PhotoImage(
            file=relative_to_assets("button_4.png"))
        button_4 = Button(
            image=button_image_4,
            borderwidth=0,
            highlightthickness=0,
            relief="flat"
        )
        button_4.place(
            x=0.0,
            y=265.0,
            width=371.0,
            height=64.0
        )

        button_image_hover_4 = PhotoImage(
            file=relative_to_assets("button_hover_2.png"))

        def button_4_hover(e):
            button_4.config(
                image=button_image_hover_4
            )
        def button_4_leave(e):
            button_4.config(
                image=button_image_4
            )

        button_4.bind('<Enter>', button_4_hover)
        button_4.bind('<Leave>', button_4_leave)


        button_image_5 = PhotoImage(
            file=relative_to_assets("button_5.png"))
        button_5 = Button(
            image=button_image_5,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: show_th1(master),
            relief="flat"
        )
        button_5.place(
            x=0.0,
            y=353.0,
            width=371.0,
            height=64.0
        )

        button_image_hover_5 = PhotoImage(
            file=relative_to_assets("button_hover_3.png"))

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
            command=lambda: show_settings1(master),
            relief="flat"
        )
        button_6.place(
            x=0.0,
            y=445.0,
            width=371.0,
            height=64.0
        )

        button_image_hover_6 = PhotoImage(
            file=relative_to_assets("button_hover_4.png"))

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
        #SIDEBAR

        # Priority Dropdown (custom with color)
        priority_colors = {
            "None": "#000000",
            "Urgent": "#C00000",
            "Important": "#E2CC00",
            "Minimal": "#196B00"
        }

        def update_priority_color(*args):
            color = priority_colors.get(priority_var.get(), "#000000")
            priority_dropdown.configure(text_color=color)

        priority_dropdown = ctk.CTkComboBox(
            master,
            variable=priority_var,
            values=priority_options,
            font=("LeagueSpartan", 20),
            width=585,
            height=54,
            fg_color="#FFFFFF",
            dropdown_fg_color="#FFFFFF",
            dropdown_font=("LeagueSpartan", 20),
            border_width=1.5,
            border_color="#000000",
            state="readonly"
        )
        priority_dropdown.place(x=620.0, y=305.0)

        # Set initial color
        update_priority_color()

        # Bind color update on selection
        priority_var.trace_add('write', update_priority_color)

        # Reminder Dropdown
        reminder_dropdown = ctk.CTkComboBox(
            master,
            variable=reminder_var,
            values=reminder_options,
            font=("LeagueSpartan", 20),
            width=585,
            height=54,
            fg_color="#FFFFFF",
            dropdown_fg_color="#FFFFFF",
            dropdown_font=("LeagueSpartan", 20),
            border_width=1.5,
            border_color="#000000",
            state="readonly" 
        )
        reminder_dropdown.place(x=620.0, y=370.0)

        # Checklist Frame with Scrollbar
        checklist_frame = Frame(master, bg="#FFFFFF", highlightbackground="#000000", highlightthickness=1.5)
        checklist_frame.place(x=480.0, y=480.0, width=725, height=170)

        # Create a canvas for scrolling
        checklist_canvas = Canvas(checklist_frame, bg="#FFFFFF")
        scrollbar = Scrollbar(checklist_frame, orient="vertical", command=checklist_canvas.yview)
        scrollable_frame = Frame(checklist_canvas, bg="#FFFFFF")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: checklist_canvas.configure(scrollregion=checklist_canvas.bbox("all"))
        )

        checklist_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        checklist_canvas.configure(yscrollcommand=scrollbar.set)

        checklist_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Add safe mouse wheel scrolling
        def _on_mousewheel(event):
            if checklist_canvas.winfo_exists():
                checklist_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        checklist_canvas.bind_all("<MouseWheel>", _on_mousewheel)

        def remove_last_checklist_item():
            if checklist_item_frames:
                frame, text_var = checklist_item_frames.pop()
                if text_var in checklist_items:
                    checklist_items.remove(text_var)
                frame.destroy()

        # Button column (OUTSIDE the checklist_frame, so always visible)
        button_column = Frame(master, bg="#FFFFFF", highlightbackground="#FFFFFF", highlightthickness=0)
        button_column.place(x=430, y=500, width=35, height=70)

        add_button = ctk.CTkButton(
            button_column,
            text="+",
            command=add_checklist_item,
            fg_color="#4CAF50",
            hover_color="#388E3C",
            text_color="#FFFFFF",
            font=ctk.CTkFont(family="Consolas", size=14, weight="bold"),
            width=50,
            height=30,
            corner_radius=8,
            cursor="hand2"
        )
        add_button.pack(fill='x', pady=(0, 10))

        minus_button = ctk.CTkButton(
            button_column,
            text="-",
            command=remove_last_checklist_item,
            fg_color="#FF4444", 
            hover_color="#B71C1C",
            text_color="#FFFFFF",
            font=ctk.CTkFont(family="Consolas", size=14, weight="bold"),
            width=50,
            height=30,
            corner_radius=8,
            cursor="hand2"
        )
        minus_button.pack(fill='x')

        def save_task():

            try:
                missing_fields = []

                fields = [
                    (title_var.get().strip(), "Task Title"),
                    (description_var.get().strip(), "Description"),
                    (due_date_var.get().strip(), "Due Date"),
                    (priority_var.get().strip(), "Priority"),
                ]

                for value, label in fields:
                    if not value or value == "None":
                        missing_fields.append(label)

                checklist_texts = [text_var.get().strip() for text_var in checklist_items if text_var.get().strip()]
                if not checklist_texts:
                    missing_fields.append("Checklist Item")

                if missing_fields:
                    message = "Please fill in the following required fields:\n\n"
                    message += "\n".join(f"• {field}" for field in missing_fields)
                    messagebox.showerror("Missing Information", message)
                    return

                save_to_database(
                    user_id,
                    title_var.get().strip(),
                    description_var.get().strip(),
                    due_date_var.get().strip(),
                    priority_var.get(),
                    reminder_var.get(),
                    checklist_texts
                )
                messagebox.showinfo("Success", "Task saved successfully!")
                schedule_reminders(master)
                show_task_list(master)

            except Exception as e:
                messagebox.showerror("Error", f"Failed to save task: {str(e)}")

        def clear_fields():
            title_var.set("")
            description_var.set("")
            due_date_var.set("")
            priority_var.set(priority_options[0])
            reminder_var.set(reminder_options[0])
       
            # Clear checklist items
            for frame, _ in checklist_item_frames:
                frame.destroy()
            checklist_items.clear()
            checklist_vars.clear()
            checklist_item_frames.clear()

            update_priority_color()

        # Cancel button
        button_cancel = ctk.CTkButton(
            master,
            text="Cancel",
            command=lambda: [clear_fields(), show_task_list(master)],
            fg_color="#F5F5F5",
            hover_color="#e0e0e0",
            text_color="#000716",
            font=("LeagueSpartan", 20),
            width=140,
            height=54,
            corner_radius=8,
            border_width=1.5,
            border_color="#380909"    
        )
        button_cancel.place(x=890.0, y=680.0)

        button_2 = ctk.CTkButton(
            master,
            text="Save",
            command=save_task,
            fg_color="#800080",
            hover_color="#660066",
            text_color="#FFFFFF",
            font=("LeagueSpartan", 20),
            width=140,
            height=54,
            corner_radius=8,
            border_width=1.5,
            border_color="#000000"      
        )
        button_2.place(x=1050.0, y=680.0)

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
        
        master.image = [button_3, button_4, button_5, button_6, button_image_hover_3,button_image_hover_4, button_image_hover_5, button_image_hover_6, image_image_1]
