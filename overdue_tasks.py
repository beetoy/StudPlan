import customtkinter as ctk
from tkinter import Button, PhotoImage, Canvas
from datetime import datetime
from database import get_overdue_tasks, get_user_id
from app_navigation import show_dashboard, show_task_list, show_th3, show_settings1, show_task_details
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

def relative_to_assets(path: str) -> Path:
    OUTPUT_PATH = Path(__file__).parent
    ASSETS_PATH = OUTPUT_PATH / "assets" / "frame1"
    return ASSETS_PATH / Path(path)

def create_overdue_tasks_screen(master):
    user_id = get_user_id()
    overdue_tasks = get_overdue_tasks(user_id)
    
    for widget in master.winfo_children():
        widget.destroy()

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    # Sidebar background
    sidebar = Canvas(
        master,
        bg="#D8E7F7",
        height=800,
        width=371,
        bd=0,
        highlightthickness=0,
        relief="ridge"
    )
    sidebar.place(x=0, y=0)

    # StudPlan Logo
    logo_image = PhotoImage(file=relative_to_assets("image_1.png"))
    sidebar.create_image(185.0, 84.0, image=logo_image)
    sidebar.logo_image = logo_image  # Prevent garbage collection

    # Dashboard Button
    button_image_4 = PhotoImage(file=relative_to_assets("button_4.png"))
    button_image_hover_4 = PhotoImage(file=relative_to_assets("button_hover_1.png"))
    button_4 = Button(
        image=button_image_4,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_dashboard(master),
        relief="flat"
    )
    button_4.place(
        x=0.0,
        y=168.0,
        width=371.0,
        height=64.0
    )
    def button_4_hover(e):
        button_4.config(image=button_image_hover_4)
    def button_4_leave(e):
        button_4.config(image=button_image_4)
    button_4.bind('<Enter>', button_4_hover)
    button_4.bind('<Leave>', button_4_leave)

    # Task Button
    button_image_5 = PhotoImage(file=relative_to_assets("button_5.png"))
    button_image_hover_5 = PhotoImage(file=relative_to_assets("button_hover_2.png"))
    button_5 = Button(
        image=button_image_5,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_task_list(master),
        relief="flat"
    )
    button_5.place(
        x=0.0,
        y=265.0,
        width=371.0,
        height=64.0
    )
    def button_5_hover(e):
        button_5.config(image=button_image_hover_5)
    def button_5_leave(e):
        button_5.config(image=button_image_5)
    button_5.bind('<Enter>', button_5_hover)
    button_5.bind('<Leave>', button_5_leave)

    # Task History Button
    button_image_6 = PhotoImage(file=relative_to_assets("button_6.png"))
    button_image_hover_6 = PhotoImage(file=relative_to_assets("button_hover_3.png"))
    button_6 = Button(
        image=button_image_6,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_th3(master),
        relief="flat"
    )
    button_6.place(
        x=0.0,
        y=353.0,
        width=371.0,
        height=64.0
    )
    def button_6_hover(e):
        button_6.config(image=button_image_hover_6)
    def button_6_leave(e):
        button_6.config(image=button_image_6)
    button_6.bind('<Enter>', button_6_hover)
    button_6.bind('<Leave>', button_6_leave)

    # Settings Button
    button_image_7 = PhotoImage(file=relative_to_assets("button_7.png"))
    button_image_hover_7 = PhotoImage(file=relative_to_assets("button_hover_4.png"))
    button_7 = Button(
        image=button_image_7,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_settings1(master),
        relief="flat"
    )
    button_7.place(
        x=0.0,
        y=445.0,
        width=371.0,
        height=64.0
    )
    def button_7_hover(e):
        button_7.config(image=button_image_hover_7)
    def button_7_leave(e):
        button_7.config(image=button_image_7)
    button_7.bind('<Enter>', button_7_hover)
    button_7.bind('<Leave>', button_7_leave)

    # Main Title
    ctk.CTkLabel(master, text="OVERDUE TASKS", font=("LeagueSpartan Bold", 38), text_color="#C74B54").place(x=410, y=70)

    scrollable_frame = ctk.CTkScrollableFrame(
        master=master,
        width=750,
        height=500,
        fg_color="#FFFFFF"
    )
    scrollable_frame.place(x=403, y=120)

    class Task:
        def __init__(self, id, title, description, due_date, priority, status):
            self.id = id
            self.title = title
            self.description = description
            self.due_date = due_date
            self.priority = priority
            self.status = status

    class TaskManager:
        def __init__(self, tasks):
            self.tasks = [Task(t[0], t[2], t[3], t[4], t[5], t[8]) for t in tasks]
        def complete_task(self, index):
            from database import update_task_status
            task = self.tasks[index]
            update_task_status(task.id, "Completed")
            self.tasks.pop(index)
        def delete_task(self, index):
            from database import delete_task
            task = self.tasks[index]
            delete_task(task.id)
            self.tasks.pop(index)

    task_manager = TaskManager(overdue_tasks)
    task_frames = []
    task_checkout_buttons = []

    def handle_checkout(index):
        response = messagebox.askyesnocancel(
            "Task Checkout",
            "What would you like to do with this task?\n\nYes - Mark as Completed\nNo (Delete) - Delete Task\nCancel - Keep Task"
        )
        if response is True:
            task_manager.complete_task(index)
            update_task_display()
        elif response is False:
            task_manager.delete_task(index)
            update_task_display()

    def update_task_display():
        for frame in task_frames:
            frame.destroy()
        task_frames.clear()
        task_checkout_buttons.clear()
        # Re-fetch overdue tasks
        all_tasks = get_overdue_tasks(user_id)
        now = datetime.now()
        overdue_tasks = [
            task for task in all_tasks
            if str(task[8]).strip().lower() != 'completed' and
               datetime.strptime(task[4], "%Y-%m-%d %I:%M %p") < now
        ]
        task_manager.tasks = [Task(t[0], t[2], t[3], t[4], t[5], t[8]) for t in overdue_tasks]
        for i, task in enumerate(task_manager.tasks):
            create_task_frame(task, i)

    def create_task_frame(task, index):
        frame = ctk.CTkFrame(
            scrollable_frame,
            fg_color="#FFFFFF",
            border_color="#505050",
            border_width=1.5,
            corner_radius=12,
            width=760,
            height=180
        )
        frame.pack(fill='x', pady=10, padx=10)
        frame.pack_propagate(False)

        def on_frame_click(event):
            show_task_details(master, task.id, back_screen="overdue")
        frame.bind('<Button-1>', on_frame_click)
        frame.bind('<Enter>', lambda e: frame.configure(border_color="#2194FF"))
        frame.bind('<Leave>', lambda e: frame.configure(border_color="#505050"))

        priority_colors = {
            "Urgent": "#FF4444",
            "Important": "#FFBB33",
            "Minimal": "#00C851",
        }
        priority_label = ctk.CTkLabel(
            frame,
            text=task.priority.upper(),
            fg_color=priority_colors.get(task.priority, "#FFFFFF"),
            text_color="white",
            font=ctk.CTkFont(family="Arial", size=24, weight="bold"),
            corner_radius=6,
            padx=5,
            pady=5
        )
        priority_label.pack(anchor='w', pady=(15, 0), padx=(15,0))
        priority_label.bind('<Button-1>', on_frame_click)

        title_label = ctk.CTkLabel(
            frame,
            text=task.title.upper(),
            fg_color="#FFFFFF",
            text_color="#145DA0",
            font=ctk.CTkFont(family="Arial", size=18, weight="bold"),
            anchor="w"
        )
        title_label.pack(anchor='w', pady=(10, 0), padx=(25,0))
        title_label.bind('<Button-1>', on_frame_click)

        description_label = ctk.CTkLabel(
            frame,
            text=task.description,
            fg_color="#FFFFFF",
            text_color="#000000",
            font=ctk.CTkFont(family="Arial", size=14),
            anchor="w",
            wraplength=700
        )
        description_label.pack(anchor='w', pady=(5, 0), padx=(45,0))
        description_label.bind('<Button-1>', on_frame_click)

        due_label = ctk.CTkLabel(
            frame,
            text=f"Due: {task.due_date}",
            fg_color="#FFFFFF",
            text_color="#C74B54",
            font=ctk.CTkFont(family="Arial", size=14),
            anchor="w"
        )
        due_label.pack(anchor='w', pady=(5, 0), padx=(45,0))
        due_label.bind('<Button-1>', on_frame_click)

        checkout_btn = ctk.CTkButton(
            frame,
            text="Actions",
            command=lambda: handle_checkout(index),
            fg_color="#007bff",
            hover_color="#0056b3",
            text_color="white",
            font=ctk.CTkFont(family="Arial", size=14, weight="bold"),
            width=110,
            height=35,
            corner_radius=8
        )
        checkout_btn.place(relx=1.0, rely=1.0, anchor="se", x=-15, y=-15)
        task_frames.append(frame)
        task_checkout_buttons.append(checkout_btn)

    update_task_display()