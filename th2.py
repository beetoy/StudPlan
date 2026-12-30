import tkinter as tk
from pathlib import Path
import customtkinter as ctk
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage
from reminder import cancel_reminder
from app_navigation import show_dashboard, show_settings1, show_th1, show_th2, show_th3, show_task_list, show_task_details, show_overdue_tasks
from database import update_task_status, delete_task, get_user_id, get_duethisweek_tasks, get_overdue_tasks, count_completed_tasks, count_duethisweek_tasks, count_duetoday_tasks
from datetime import datetime

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / "assets" / "frame5"

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)

def create_th2(master):
    user_id = get_user_id()

    def search_action():
        query = search_entry.get().strip().lower()
        if not query:
            display_tasks()
            return
        weekly_tasks = get_duethisweek_tasks(user_id)
        filtered_tasks = []
        for task in weekly_tasks:
            if (
                query in str(task[2]).lower() or    # title
                query in str(task[3]).lower()       # description
            ):
                filtered_tasks.append(task)
        display_tasks(filtered_tasks)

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
        0.0,
        0.0,
        371.0,
        800.0,
        fill="#D8E7F7",
        outline="")

    master.image_image_1 = PhotoImage(
        file=relative_to_assets("image_1.png"))
    image_1 = canvas.create_image(
        185.0,
        84.0,
        image=master.image_image_1
    )

    scrollable_frame = ctk.CTkScrollableFrame(
        master=master,
        width=750,
        height=400,
        fg_color="#FFFFFF"
    )
    scrollable_frame.place(x=403, y=250)

    button_image_1 = PhotoImage(
        file=relative_to_assets("button_1.png"))
    button_1 = Button(
        image=button_image_1,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_dashboard(master),
        relief="flat"
    )
    button_1.place(
        x=0.0,
        y=168.0,
        width=371.0,
        height=64.0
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
        file=relative_to_assets("button_2.png"))
    button_2 = Button(
        image=button_image_2,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_task_list(master),
        relief="flat"
    )
    button_2.place(
        x=0.0,
        y=265.0,
        width=371.0,
        height=64.0
    )

    button_image_hover_2 = PhotoImage(
        file=relative_to_assets("button_hover_2.png"))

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
        file=relative_to_assets("button_3.png"))
    button_3 = Button(
        image=button_image_3,
        borderwidth=0,
        highlightthickness=0,
        relief="flat"
    )
    button_3.place(
        x=0.0,
        y=353.0,
        width=371.0,
        height=64.0
    )

    button_image_hover_3 = PhotoImage(
        file=relative_to_assets("button_hover_3.png"))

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
        command=lambda: show_settings1(master),
        relief="flat"
    )
    button_4.place(
        x=0.0,
        y=445.0,
        width=371.0,
        height=64.0
    )

    button_image_hover_4 = PhotoImage(
        file=relative_to_assets("button_hover_4.png"))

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

    # Create entry for search
    search_entry = ctk.CTkEntry(
        master=master,
        placeholder_text="Search...",
        width=600,
        height=40,
        corner_radius=10
    )
    search_entry.place(x=420, y=40)

    def on_search_entry_change(event):
        if not search_entry.get().strip():
            display_tasks()
    search_entry.bind('<KeyRelease>', on_search_entry_change)

    # Search Button
    search_button = ctk.CTkButton(
        master=master,
        text="Search",
        command=search_action,
        width=100,
        height=35,
        corner_radius=10
    )
    search_button.place(x=1050, y=42)

    button_image_8 = PhotoImage(
        file=relative_to_assets("button_8.png"))
    button_8 = Button(
        image=button_image_8,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_th1(master),
        relief="flat"
    )
    button_8.place(
        x=420.0,
        y=103.0,
        width=206.5500030517578,
        height=129.0
    )

    due_today_count = count_duetoday_tasks(user_id)
    due_today_label = ctk.CTkLabel(
        master,
        text=str(due_today_count),
        text_color="#145DA0",
        font=ctk.CTkFont(family="LeagueSpartan", size=64, weight="bold"),
        fg_color="#d8e7f7"
    )
    due_today_label.place(x=505, y=140)

    button_image_9 = PhotoImage(
        file=relative_to_assets("button_9.png"))
    button_9 = Button(
        image=button_image_9,
        borderwidth=0,
        highlightthickness=0,
        relief="flat"
    )
    button_9.place(
        x=690.0,
        y=103.5,
        width=206.5500030517578,
        height=129.0
    )

    due_thisweek_count = count_duethisweek_tasks(user_id)
    due_thisweek_label = ctk.CTkLabel(
        master,
        text=str(due_thisweek_count),
        text_color="#145DA0",
        font=ctk.CTkFont(family="LeagueSpartan", size=64, weight="bold"),
        fg_color="#d8e7f7"
    )
    due_thisweek_label.place(x=775, y=140)

    button_image_10 = PhotoImage(
        file=relative_to_assets("button_10.png"))
    button_10 = Button(
        image=button_image_10,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_th3(master),
        relief="flat"
    )
    button_10.place(
        x=950.0,
        y=103.5,
        width=206.5513916015625,
        height=129.0
    )

    completed_count = count_completed_tasks(user_id)
    completed_label = ctk.CTkLabel(
        master,
        text=str(completed_count),
        text_color="#145DA0",
        font=ctk.CTkFont(family="LeagueSpartan", size=64, weight="bold"),
        fg_color="#d8e7f7"
    )
    completed_label.place(x=1035, y=140)

    master.images = [button_image_1, button_image_2, button_image_3, button_image_4, button_image_8, button_image_9, button_image_10]

    def display_tasks(tasks=None):
        for widget in scrollable_frame.winfo_children():
            widget.destroy()
        shown = False
        priority_colors = {
            "Urgent": "#FF4444",
            "Important": "#FFBB33",
            "Minimal": "#00C851",
        }
        if tasks is None:
            tasks = get_duethisweek_tasks(user_id)
        for task in tasks:
            try:
                shown = True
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
                def on_frame_enter(e, f=frame): f.configure(border_color="#2194FF")
                def on_frame_leave(e, f=frame): f.configure(border_color="#000000")
                frame.bind('<Enter>', on_frame_enter)
                frame.bind('<Leave>', on_frame_leave)
                def on_frame_click(event, task_id=task[0]):
                    show_task_details(master, task_id, back_screen="th2")
                frame.bind('<Button-1>', on_frame_click)
                priority_label = ctk.CTkLabel(
                    frame,
                    text=task[5].upper(),
                    fg_color=priority_colors.get(task[5], "#FF4444"),
                    text_color="white",
                    font=ctk.CTkFont(family="Arial", size=24, weight="bold"),
                    corner_radius=6,
                    padx=5,
                    pady=5
                )
                priority_label.pack(anchor='w', pady=(15, 0), padx=(15,0))
                title_label = ctk.CTkLabel(
                    frame,
                    text=task[2].upper(),
                    fg_color="#FFFFFF",
                    text_color="#145DA0",
                    font=ctk.CTkFont(family="Arial", size=18, weight="bold"),
                    anchor="w"
                )
                title_label.pack(anchor='w', pady=(10, 0), padx=(25,0))

                desc_words = task[3]
                if len(desc_words) > 100:
                    short_desc = (desc_words[:100]) + "..."
                else:
                    short_desc = task[3]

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

                # Add due date label
                now = datetime.now()
                try:
                    due_date = datetime.strptime(task[4], "%Y-%m-%d %I:%M %p")
                except Exception:
                    due_date = now
                is_overdue = (due_date < now)
                due_color = "#C74B54" if is_overdue else "#555555"
                
                due_label = ctk.CTkLabel(
                    frame,
                    text=f"Due: {task[4]}",
                    fg_color="#FFFFFF",
                    text_color=due_color,
                    font=ctk.CTkFont(family="Arial", size=14),
                    anchor="w"
                )
                due_label.pack(anchor='w', pady=(5, 0), padx=(45,0))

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
                
                def handle_checkout(task_id=task[0]):
                    choice = checkout_dialog(master)
                    if choice == 'complete':
                        cancel_reminder(task_id)
                        update_task_status(task_id, "Completed")
                        show_th2(master)
                    elif choice == 'delete':
                        cancel_reminder(task_id)
                        delete_task(task_id)
                        show_th2(master)

                actions_btn = ctk.CTkButton(
                    frame,
                    text="Actions",
                    fg_color="#007bff",
                    hover_color="#0056b3",
                    text_color="white",
                    font=ctk.CTkFont(family="Arial", size=14, weight="bold"),
                    width=110,
                    height=35,
                    corner_radius=8,
                    command=handle_checkout
                )

                actions_btn.place(relx=1.0, rely=1.0, anchor="se", x=-15, y=-15)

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
                
            except Exception:
                continue
        if not shown:
            ctk.CTkLabel(scrollable_frame, text="📅A task-free week ahead—breathe easy!", text_color="#145DA0", font=("Arial", 28, "bold")).pack(pady=30)
    display_tasks()