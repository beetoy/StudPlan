from pathlib import Path
import tkinter as tk
import customtkinter as ctk
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage
from reminder import cancel_reminder
from database import get_tasks, update_task_status, delete_task, get_user_id, get_overdue_tasks
from app_navigation import show_dashboard, show_th1, show_settings1, show_add_task, show_overdue_tasks, show_task_list
from datetime import datetime


OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / "assets" / "frame7"

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)

def create_tc1(master):
    user_id = get_user_id()
    overdue_tasks = get_overdue_tasks(user_id)

    canvas = Canvas(
        master,
        bg = "#FFFFFF",
        height = 800,
        width = 1280,
        bd = 0,
        highlightthickness=0,
        relief = "ridge"
    )


    canvas.place(x = 0, y = 0)
    canvas.create_text(
        420.0,
        50.0,
        anchor="nw",
        text="TASKS",
        fill="#145DA0",
        font=("LeagueSpartan Bold", 38)
    )

    canvas.create_rectangle(
        0.0,
        0.0,
        371.0,
        800.0,
        fill="#D8E7F7",
        outline="")


    image_image_1 = PhotoImage(
        file=relative_to_assets("image_1.png"))
    image_1 = canvas.create_image(
        185.0,
        84.0,
        image=image_image_1
    )


    button_image_4 = PhotoImage(
        file=relative_to_assets("button_4.png"))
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


    button_image_hover_4 = PhotoImage(
        file=relative_to_assets("button_hover_1.png"))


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
        relief="flat"
    )
    button_5.place(
        x=0.0,
        y=265.0,
        width=371.0,
        height=64.0
    )


    button_image_hover_5 = PhotoImage(
        file=relative_to_assets("button_hover_2.png"))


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
        command=lambda: show_th1(master),
        relief="flat"
    )
    button_6.place(
        x=0.0,
        y=353.0,
        width=371.0,
        height=64.0
    )


    button_image_hover_6 = PhotoImage(
        file=relative_to_assets("button_hover_3.png"))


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
        command=lambda: show_settings1(master),
        relief="flat"
    )
    button_7.place(
        x=0.0,
        y=445.0,
        width=371.0,
        height=64.0
    )


    button_image_hover_7 = PhotoImage(
        file=relative_to_assets("button_hover_4.png"))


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


    class Task:
        def __init__(self, id, title, due_date, priority, status="Unfinished", description=""):
            self.id = id
            self.title = title
            self.due_date = due_date
            self.priority = priority
            self.status = status
            self.description = description

    class TaskManager:
        def __init__(self, user_id):
            self.tasks = []
            self.load_tasks()

        def load_tasks(self):
            self.tasks = []
            db_tasks = get_tasks(user_id)
            for task in db_tasks:
                self.tasks.append(Task(task[0], task[2], task[4], task[5], task[7], task[3]))
            

        def complete_task(self, index):
            if 0 <= index < len(self.tasks):
                task = self.tasks[index]
                update_task_status(task.id, "Completed")
                self.load_tasks()  # Reload tasks after update

        def delete_task(self, index):
            if 0 <= index < len(self.tasks):
                task = self.tasks[index]
                delete_task(task.id)
                self.load_tasks()  # Reload tasks after deletion

    task_manager = TaskManager(user_id)

    # Task frames and buttons
    task_frames = []
    task_checkout_buttons = []

    # --- Scrollable Task Area ---
    scrollable_task_frame = ctk.CTkScrollableFrame(
        master,
        width=750,
        height=570,
        fg_color="#FFFFFF",
        corner_radius=12
    )
    scrollable_task_frame.place(x=410, y=125)

    def create_task_frame(task, index):
        frame = ctk.CTkFrame(
            scrollable_task_frame,
            fg_color="#FFFFFF",
            border_color="#000000",
            border_width=1.5,
            corner_radius=12,
            width=750,
            height=180
        )
        frame.pack(fill='x', pady=(0,10), padx=10)
        frame.pack_propagate(False)

        # Define the click handler BEFORE using it
        def on_frame_click(event):
            from app_navigation import show_task_details
            show_task_details(master, task.id)

        frame.bind('<Button-1>', on_frame_click)
        frame.bind('<Enter>', lambda e: frame.configure(border_color="#0084FF"))
        frame.bind('<Leave>', lambda e: frame.configure(border_color="#000000"))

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

        title_label = ctk.CTkLabel(
            frame,
            text=task.title.upper(),
            fg_color="#FFFFFF",
            text_color="#145DA0",
            font=ctk.CTkFont(family="Arial", size=18, weight="bold"),
            anchor="w"
        )
        title_label.pack(anchor='w', pady=(10, 0), padx=(25,0))

        desc_words = task.description
        if len(desc_words) > 100:
            short_desc = (desc_words[:100]) + "..."
        else:
            short_desc = task.description
        description_label = ctk.CTkLabel(
            frame,
            text=short_desc,
            fg_color="#FFFFFF",
            text_color="#000000",
            font=ctk.CTkFont(family="Arial", size=14),
            anchor="w",
            justify="left",
            wraplength=630
        )
        description_label.pack(anchor='w', pady=(5, 0), padx=(45,0))

        # Add due date label with color logic
        now = datetime.now()
        try:
            due_date = datetime.strptime(task.due_date, "%Y-%m-%d %I:%M %p")
        except Exception:
            due_date = now
        is_overdue = (due_date < now)
        due_color = "#C74B54" if is_overdue else "#555555"

        due_label = ctk.CTkLabel(
            frame,
            text=f"Due: {task.due_date}",
            fg_color="#FFFFFF",
            text_color=due_color,
            font=ctk.CTkFont(family="Arial", size=14),
            anchor="w"
        )
        due_label.pack(anchor='w', pady=(5, 0), padx=(45,0))

        checkout_btn = ctk.CTkButton(
            frame,
            text="Actions",
            command=lambda: handle_checkout(index),
            fg_color="#1771d1",
            hover_color="#007bff",
            text_color="white",
            font=ctk.CTkFont(family="Arial", size=16, weight="bold"),
            width=110,
            height=35,
            corner_radius=8
        )
        checkout_btn.place(relx=1.0, rely=1.0, anchor="se", x=-15, y=-15)

        # Now the function is defined, so this works:
        for label in [priority_label, title_label, description_label]:
            label.bind('<Button-1>', on_frame_click)

        task_frames.append(frame)
        task_checkout_buttons.append(checkout_btn)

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
        # No button shown if no overdue tasks
        pass

    def checkout_dialog(parent):
        dialog = tk.Toplevel(parent)
        dialog.title("Task Checkout")
        dialog.grab_set_global()

        tk.Label(dialog, text="What would you like to do with this task?",font=ctk.CTkFont(family="Arial", size=16)).pack(padx=10, pady=10)
        result = {'choice': None}
        def on_complete():
            result['choice'] = 'complete'
            dialog.destroy()
        def on_delete():
            result['choice'] = 'delete'
            dialog.destroy()
        def on_keep():
            result['choice'] = 'keep'
            dialog.destroy()

        btn_frame = tk.Frame(dialog)
        btn_frame.pack(pady=5)

        #Action Buttons
        actions_btn_complete = ctk.CTkButton(
            btn_frame,
            text="Mark as Completed",
            fg_color="#00a025",
            hover_color="#00CE2D",
            text_color="white",
            font=ctk.CTkFont(family="Arial", size=14, weight="bold"),
            corner_radius=8,
            command=on_complete
        )
        actions_btn_complete.pack(side="left", padx=5)

        actions_btn_delete = ctk.CTkButton(
            btn_frame,
            text="Delete Task",
            fg_color="#be0013",
            hover_color="#e00016",
            text_color="white",
            font=ctk.CTkFont(family="Arial", size=14, weight="bold"),
            corner_radius=8,
            command=on_delete
        )
        actions_btn_delete.pack(side="left", padx=5)

        actions_btn_keep = ctk.CTkButton(
            btn_frame,
            text="Keep Task",
            fg_color="#0063cc",
            hover_color="#007bff",
            text_color="white",
            font=ctk.CTkFont(family="Arial", size=14, weight="bold"),
            corner_radius=8,
            command=on_keep
        )
        actions_btn_keep.pack(side="left", padx=5)

        # Center the dialog over the parent window
        dialog.update_idletasks()
        parent_x = parent.winfo_rootx()
        parent_y = parent.winfo_rooty()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        dialog_width = dialog.winfo_width()
        dialog_height = dialog.winfo_height()
        x = parent_x + (parent_width // 2) - (dialog_width // 2)
        y = parent_y + (parent_height // 2) - (dialog_height // 2)
        dialog.geometry(f"+{x}+{y}")

        parent.wait_window(dialog)
        return result['choice']

    def handle_checkout(index):
        choice = checkout_dialog(master)
        task = task_manager.tasks[index]
        task_id = task.id

        if choice == 'complete':
            cancel_reminder(task_id)
            task_manager.complete_task(index)
            update_task_display()
            show_task_list(master)
            
        elif choice == 'delete':
            cancel_reminder(task_id)
            task_manager.delete_task(index)
            update_task_display()
            show_task_list(master)

    def update_task_display():
        for frame in task_frames:
            frame.destroy()
        task_frames.clear()
        task_checkout_buttons.clear()
        task_manager.load_tasks()  # Reload tasks from database
        for i, task in enumerate(task_manager.tasks):
            create_task_frame(task, i)

    # Add New Task button with bold style
    def add_new_task():
        show_add_task(master)

    add_task_btn = ctk.CTkButton(
        master,
        text="Add Task",
        command=add_new_task,
        fg_color="#9c78e0",
        hover_color="#9863fc",
        width=160,
        height=45,
        font=("LeagueSpartan Bold", 20, "bold"),
        corner_radius=8,
        text_color="#ffffff"
    )
    add_task_btn.place(x=1010.0, y=60.0)

    # Initialize task display
    update_task_display()
    master.image =[button_image_hover_6, button_image_hover_5, button_image_hover_4, button_4, button_5, button_6, button_7, image_image_1]