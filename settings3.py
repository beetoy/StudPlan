from pathlib import Path
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage
import customtkinter as ctk
from database import get_user_id, get_overdue_tasks
from app_navigation import show_dashboard, show_settings1, show_settings4, show_th1, show_task_list, show_overdue_tasks


OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / "assets" / "frame3"

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)


def create_settings3(master):
    user_id = get_user_id()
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
        command=lambda: show_th1(master),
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


    canvas.create_text(
        427.0,
        35.0,
        anchor="nw",
        text="Theme",
        fill="#145DA0",
        font=("LeagueSpartan Bold", 48 * -1)
    )

    canvas.create_text(
        456.0,
        208.0,
        anchor="nw",
        text="Task Color by Deadline",
        fill="#2A274B",
        font=("Arimo Bold", 24 * -1)
    )

    # Create rectangles and store their IDs
    canvas.create_rectangle(
        456.0,
        258.0,
        706.0,
        298.0,
        fill="#FF4444",
        outline="")

    canvas.create_rectangle(
        456.0,
        345.0,
        706.0,
        385.0,
        fill="#FFBB33",
        outline="")

    canvas.create_rectangle(
        456.0,
        432.0,
        706.0,
        472.0,
        fill="#00C851",
        outline="")

    canvas.create_rectangle(
        778.0,
        258.0,
        818.0,
        298.0,
        fill="#FF4444",
        outline="")

    canvas.create_rectangle(
        778.0,
        345.0,
        818.0,
        385.0,
        fill="#FFBB33",
        outline="")

    canvas.create_rectangle(
        778.0,
        432.0,
        818.0,
        472.0,
        fill="#00C851",
        outline="")

    canvas.create_text(
        538.0,
        266.0,
        anchor="nw",
        text="Urgent",
        fill="#FFFFFF",
        font=("LeagueSpartan Bold", 24 * -1)
    )

    canvas.create_text(
        530.0,
        352.0,
        anchor="nw",
        text="Important",
        fill="#FFFFFF",
        font=("LeagueSpartan Bold", 24 * -1)
    )

    canvas.create_text(
        538.0,
        438.0,
        anchor="nw",
        text="Minimal",
        fill="#FFFFFF",
        font=("LeagueSpartan Bold", 24 * -1)
    )

    canvas.create_rectangle(
        984.0,
        0.0,
        1279.0,
        800.0,
        fill="#d6edf7",
        outline="")

    button_image_5 = PhotoImage(
        file=relative_to_assets("button_5.png"))
    button_5 = Button(
        image=button_image_5,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_settings1(master),
        relief="flat"
    )
    button_5.place(
        x=984.0,
        y=135.0,
        width=295.0,
        height=107.0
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
        file=relative_to_assets("button_7.png"))
    button_6 = Button(
        image=button_image_6,
        borderwidth=0,
        highlightthickness=0,
        relief="flat"
    )
    button_6.place(
        x=984.0,
        y=275.0,
        width=295.0,
        height=107.0
    )

    button_image_hover_6 = PhotoImage(
        file=relative_to_assets("button_hover_7.png"))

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
        file=relative_to_assets("button_8.png"))
    button_7 = Button(
        image=button_image_7,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: show_settings4(master),
        relief="flat"
    )
    button_7.place(
        x=984.0,
        y=415.0,
        width=295.0,
        height=107.0
    )

    button_image_hover_7 = PhotoImage(
        file=relative_to_assets("button_hover_8.png"))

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