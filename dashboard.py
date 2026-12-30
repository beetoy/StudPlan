import customtkinter as ctk
from pathlib import Path
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage
from reminder import schedule_reminders
from database import get_user_id, count_completed_tasks, count_duethisweek_tasks, count_duetoday_tasks, get_user_info, get_urgent_tasks, get_important_tasks, get_minimal_tasks, get_overdue_tasks
from app_navigation import show_task_list, show_overdue_tasks, show_th1, show_th2, show_th3, show_settings1

OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / "assets" / "frame1"

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)

def create_dashboard_screen(master):
    user_id = get_user_id()
    overdue_button = None
    schedule_reminders(master)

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
    button_image_1 = PhotoImage(
        file=relative_to_assets("button_1.png"))
    button_1 = canvas.create_image(563.0, 175.0, image=button_image_1)
    due_today_count = count_duetoday_tasks(user_id)
    
    text_1 = canvas.create_text(
        563.0,
        190.0,
        text=due_today_count,
        fill="#145DA0",
        font=("LeagueSpartan Bold", 64 * -1)
    )
    def on_button1_click(event):
        show_th1(master)
    canvas.tag_bind(button_1, "<Button-1>", on_button1_click)
    canvas.tag_bind(text_1, "<Button-1>", on_button1_click)

    button_image_2 = PhotoImage(
        file=relative_to_assets("button_2.png"))
    button_2 = canvas.create_image(827.0, 175.0, image=button_image_2)
    due_this_week_count = count_duethisweek_tasks(user_id)
    
    text_2 = canvas.create_text(
        827.0,
        190.0,
        text=due_this_week_count,
        fill="#145DA0",
        font=("LeagueSpartan Bold", 64 * -1)
    )
    def on_button2_click(event):
        show_th2(master)
    canvas.tag_bind(button_2, "<Button-1>", on_button2_click)
    canvas.tag_bind(text_2, "<Button-1>", on_button2_click)

    button_image_3 = PhotoImage(
        file=relative_to_assets("button_3.png"))
    button_3 = canvas.create_image(1091.0, 175.0, image=button_image_3)
    completed_count = count_completed_tasks(user_id)
    
    text_3 = canvas.create_text(
        1091.0,
        190.0,
        text=completed_count,
        fill="#145DA0",
        font=("LeagueSpartan Bold", 64 * -1)
    )
    def on_button3_click(event):
        show_th3(master)
    canvas.tag_bind(button_3, "<Button-1>", on_button3_click)
    canvas.tag_bind(text_3, "<Button-1>", on_button3_click)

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
        command=lambda: show_task_list(master),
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

    fresh_user_info = get_user_info(user_id)
    user_name = (fresh_user_info[0] if fresh_user_info else "USER").upper()

    #WELCOME MESSAGE
    canvas.create_text(
        630.0,
        23.0,
        anchor="nw",
        text=f"WELCOME {user_name}!",
        fill="#145DA0",
        font=("LeagueSpartan Bold", 40 * -1)
    )

    urgent_tasks = get_urgent_tasks(user_id)
    important_tasks = get_important_tasks(user_id)
    minimal_tasks = get_minimal_tasks(user_id)

    # Minimal Task Section
    minimal_label = ctk.CTkLabel(master, text="Minimal Task(s)", font=("LeagueSpartan Bold", 20), text_color="#00C851")
    minimal_label.place(x=830, y=530)
    minimal_scroll = ctk.CTkScrollableFrame(master, width=350, height=45, corner_radius=10, fg_color="#E8F4F8", border_width=2, border_color="#0058AA")
    minimal_scroll.place(x=830, y=560)
    if not minimal_tasks:
        ctk.CTkLabel(minimal_scroll, text="No minimal tasks.", font=("Arial", 14), text_color="#00C851").pack(anchor="w", pady=5, padx=5)
    else:
        def on_frame_click(event, task_id):
            from app_navigation import show_task_details
            show_task_details(master, task_id, back_screen="dashboard")

        for task in minimal_tasks:
            task_frame = ctk.CTkFrame(minimal_scroll, fg_color="#FFFFFF", corner_radius=8, border_width=1.5, border_color="#000000")
            task_frame.pack(fill="x", padx=5, pady=5)
            label = ctk.CTkLabel(task_frame, text=f"{task[2].upper()} (Due: {task[4]})", font=("Arial", 16), text_color="#145DA0", anchor="w")
            label.pack(anchor="w", padx=10, pady=8)

            def on_frame_enter(e, f=task_frame): f.configure(border_color="#00C851")
            def on_frame_leave(e, f=task_frame): f.configure(border_color="#000000")
            task_frame.bind('<Enter>', on_frame_enter)
            task_frame.bind('<Leave>', on_frame_leave)
            label.bind('<Enter>', on_frame_enter)
            label.bind('<Leave>', on_frame_leave)

            task_frame.bind('<Button-1>', lambda event, task_id=task[0]: on_frame_click(event, task_id))
            label.bind('<Button-1>', lambda event, task_id=task[0]: on_frame_click(event, task_id))

    # Important Task Section
    important_label = ctk.CTkLabel(master, text="Important Task(s)", font=("LeagueSpartan Bold", 20), text_color="#FFBB33")
    important_label.place(x=430, y=530)
    important_scroll = ctk.CTkScrollableFrame(master, width=350, height=45, corner_radius=10, fg_color="#E8F4F8", border_width=2, border_color="#0058AA")
    important_scroll.place(x=430, y=560)
    if not important_tasks:
        ctk.CTkLabel(important_scroll, text="No important tasks.", font=("Arial", 14), text_color="#FFBB33").pack(anchor="w", pady=5, padx=5)
    else:
        def on_frame_click(event, task_id):
            from app_navigation import show_task_details
            show_task_details(master, task_id, back_screen="dashboard")

        for task in important_tasks:
            task_frame = ctk.CTkFrame(important_scroll, fg_color="#FFFFFF", corner_radius=8, border_width=1.5, border_color="#000000")
            task_frame.pack(fill="x", padx=5, pady=5)
            label = ctk.CTkLabel(task_frame, text=f"{task[2].upper()} (Due: {task[4]})", font=("Arial", 16), text_color="#145DA0", anchor="w")
            label.pack(anchor="w", padx=10, pady=8)

            def on_frame_enter(e, f=task_frame): f.configure(border_color="#FFBB33")
            def on_frame_leave(e, f=task_frame): f.configure(border_color="#000000")
            task_frame.bind('<Enter>', on_frame_enter)
            task_frame.bind('<Leave>', on_frame_leave)
            label.bind('<Enter>', on_frame_enter)
            label.bind('<Leave>', on_frame_leave)

            task_frame.bind('<Button-1>', lambda event, task_id=task[0]: on_frame_click(event, task_id))
            label.bind('<Button-1>', lambda event, task_id=task[0]: on_frame_click(event, task_id))

    # Urgent Task Section
    urgent_label = ctk.CTkLabel(master, text="Urgent Task(s)", font=("LeagueSpartan Bold", 20), text_color="#FF4444")
    urgent_label.place(x=430, y=270)
    urgent_scroll = ctk.CTkScrollableFrame(master, width=750, height=45, corner_radius=10, fg_color="#E8F4F8", border_width=2, border_color="#0058AA")
    urgent_scroll.place(x=430, y=300)
    if not urgent_tasks:
        ctk.CTkLabel(urgent_scroll, text="No urgent tasks.", font=("Arial", 16), text_color="#FF4444").pack(anchor="w", pady=5, padx=5)
    else:
        def on_frame_click(event, task_id):
            from app_navigation import show_task_details
            show_task_details(master, task_id, back_screen="dashboard")

        for task in urgent_tasks:
            short_desc = str(task[3])
            if len(short_desc) > 40:
                desc = (short_desc[:40]) + "..."
            else:
                desc = short_desc
                
            task_frame = ctk.CTkFrame(urgent_scroll, fg_color="#FFFFFF", corner_radius=8, border_width=1.5, border_color="#000000")
            task_frame.pack(fill="x", padx=5, pady=5)
            label = ctk.CTkLabel(task_frame, text=f"{task[2].upper()}, Description: {desc} (Due: {task[4]})", font=("Arial", 16), text_color="#145DA0", anchor="w")
            label.pack(anchor="w", padx=10, pady=8)

            def on_frame_enter(e, f=task_frame): f.configure(border_color="#FF4444")
            def on_frame_leave(e, f=task_frame): f.configure(border_color="#000000")
            task_frame.bind('<Enter>', on_frame_enter)
            task_frame.bind('<Leave>', on_frame_leave)
            label.bind('<Enter>', on_frame_enter)
            label.bind('<Leave>', on_frame_leave)

            task_frame.bind('<Button-1>', lambda event, task_id=task[0]: on_frame_click(event, task_id))
            label.bind('<Button-1>', lambda event, task_id=task[0]: on_frame_click(event, task_id))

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

    master.image_refs = [button_1, button_2, button_3, button_4, button_5, button_6, button_7,
                         image_image_1, button_image_1, button_image_2, button_image_3, button_image_4,
                         button_image_hover_4, button_image_5, button_image_hover_5, button_image_6,
                         button_image_hover_6, button_image_7, button_image_hover_7]