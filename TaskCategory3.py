import tkinter as tk
from pathlib import Path
from tkinter import Canvas, Entry, Text, Button, PhotoImage, IntVar, messagebox
from reminder import cancel_reminder
from database import get_task_by_id, update_task_status, delete_task, get_user_id, get_overdue_tasks
from app_navigation import show_dashboard, show_th1, show_settings1, show_edit_task, show_task_list, show_th2, show_th3, show_overdue_tasks
import customtkinter as ctk

OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / "assets" / "frame9"

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)

def create_tc3(master, task_id=None, back_screen=None):
    user_id = get_user_id()
    overdue_tasks = get_overdue_tasks(user_id)

    # Store references to prevent garbage collection
    master.image_references = []
    master.widget_references = []

    try:
        # Get task data from database
        task_data = get_task_by_id(task_id) if task_id else None
        if not task_data:
            messagebox.showerror("Error", "Task not found")
            show_task_list(master)
            return

        # Initialize variables
        checklist_items = eval(task_data[7]) if task_data[7] else []
        checklist_vars = [IntVar() for _ in checklist_items]

        # Always create canvas and logo image
        canvas = Canvas(
            master,
            bg="#FFFFFF",
            height=800,
            width=1280,
            bd=0,
            highlightthickness=0,
            relief="ridge"
        )
        canvas.place(x=0, y=0)
        master.widget_references.append(canvas)

        canvas.create_rectangle(0.0, 0.0, 371.0, 800.0, fill="#D8E7F7", outline="")

        def go_back():
            if back_screen == "dashboard":
                show_dashboard(master)
            elif back_screen == "th1":
                show_th1(master)
            elif back_screen == "th2":
                show_th2(master)
            elif back_screen == "th3":
                show_th3(master)
            elif back_screen == "dashboard":
                show_dashboard(master)
            else:
                show_task_list(master)

        back_button = ctk.CTkButton(
            master,
            text="<",
            font=("LeagueSpartan Bold", 40),
            fg_color="#FFFFFF",
            text_color="#000000",
            hover_color="#CCCCCC",
            border_width=1.5,
            corner_radius=8,
            width=50,
            height=40,
            anchor="center",
            command=go_back
        )
        back_button.place(x=1180, y=80)
        master.widget_references.append(back_button)

        image_image_1 = PhotoImage(
            file=relative_to_assets("image_1.png"))
        image_1 = canvas.create_image(
            185.0,
            84.0,
            image=image_image_1
        )
        master.image_references.append(image_image_1)

        def check_completion_status():
            all_completed = all(var.get() == 1 for var in checklist_vars)
            button_5.configure(state='normal' if all_completed else 'disabled')

        def delete_task_handler():
            if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?"):
                try:
                    cancel_reminder(task_id)
                    delete_task(task_id)
                    messagebox.showinfo("Success", "Task deleted successfully!")
                    show_task_list(master)
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to delete task: {str(e)}")

        def edit_task():
            show_edit_task(master, task_id)

        def mark_as_completed():
            try:
                if all(var.get() == 1 for var in checklist_vars):
                    cancel_reminder(task_id)
                    update_task_status(task_id, 'Completed')
                    messagebox.showinfo("Success", "You completed this task!")
                    show_th3(master)
                else:
                    messagebox.showwarning("Warning", "Complete all checklist items first!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to mark task as completed: {str(e)}")

        #Display task details on the canvas
        canvas.create_text(430.0, 130.0, anchor="nw",
                           text=task_data[2].upper(),
                           fill="#145DA0",
                           font=("LeagueSpartan Bold", 40))
        canvas.create_text(450.0, 190.0, anchor="nw",
                            text=task_data[3],
                            fill="#000000",
                            font=("Arimo Bold", 12),
                            width=700)

        canvas.create_text(450.0, 296.0, anchor="nw",
                           text="Deadline:",
                           fill="#145DA0",
                           font=("LeagueSpartan Bold", 24 * -1))
        canvas.create_text(560.0, 298.0, anchor="nw",
                           text=task_data[4],
                           fill="#000000",
                           font=("Arimo Bold", 18 * -1))

        canvas.create_text(470.0, 323.0, anchor="nw",
                           text="Priority:",
                           fill="#145DA0",
                           font=("LeagueSpartan Bold", 24 * -1))
        canvas.create_text(560.0, 325.0, anchor="nw",
                           text=task_data[5],
                           fill="#000000",
                           font=("Arimo Bold", 18 * -1))

        canvas.create_text(440.0, 348.0, anchor="nw",
                           text="Reminder:",
                           fill="#145DA0",
                           font=("LeagueSpartan Bold", 24 * -1))
        canvas.create_text(560.0, 350.0, anchor="nw",
                           text=task_data[6],
                           fill="#000000",
                           font=("Arimo Bold", 18 * -1))



        canvas.create_text(430.0, 375.0, anchor="nw",
                           text="Checklist:",
                           fill="#145DA0",
                           font=("LeagueSpartan Bold", 28 * -1))

        # Scrollable checklist frame
        checklist_frame = ctk.CTkScrollableFrame(
            master,
            width=780,
            height=200,
            fg_color="#FFFFFF",
            border_width=1.5
        )
        checklist_frame.place(x=430, y=415)

        # Checkboxes for checklist items
        if task_data[8] == "Completed":
            for item in checklist_items:
                label = ctk.CTkLabel(
                    checklist_frame,
                    text=item,
                    font=("Arimo Bold", 18),
                    text_color="#888888",
                    fg_color="#FFFFFF",
                    anchor="w",
                    justify="left"
                )
                label.pack(anchor="w", pady=8, padx=(10,0))
        else:
            for i, var in enumerate(checklist_vars):
                checkbox = ctk.CTkCheckBox(
                    checklist_frame,
                    text="     " + checklist_items[i],
                    variable=var,
                    command=check_completion_status,
                    font=("Arimo Bold", 18),
                    fg_color="#145DA0",
                    text_color="#000000"
                )
                checkbox.pack(anchor="w", pady=8, padx=(10,0))

        def _on_mousewheel(event):
            checklist_frame._parent_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        checklist_frame.bind_all("<MouseWheel>", _on_mousewheel)

        # Priority and Status Badges
        priority_colors = {
            'Urgent': '#C74B54',
            'Important': '#E8CB52',
            'Minimal': "#008B00",
            'None': '#CCCCCC'
        }

        priority_text = task_data[5]
        badge_color = priority_colors.get(priority_text, '#C74B54')
        priority_badge = ctk.CTkLabel(
            master,
            text=f"{priority_text} Priority",
            fg_color=badge_color,
            text_color="#FFFFFF",
            font=("Arimo Bold", 20),
            corner_radius=8,
            anchor="center", 
            width=150, 
            height=40
        )
        priority_badge.place(x=430, y=80)

        status_text = task_data[8]
        status_badge = ctk.CTkLabel(
            master,
            text=status_text,
            fg_color="#D3D3D3",
            text_color="#145DA0",
            font=("Arimo Bold", 20),
            corner_radius=8,
            anchor="center", 
            width=150, 
            height=40
        )
        status_badge.place(x=610, y=80)

        # Action Buttons
        button_3 = ctk.CTkButton(
            master, text="Delete", fg_color="#AC464C", text_color="white",
            font=("LeagueSpartan", 20), command=delete_task_handler, border_width=1.5,
            width=140, height=40, corner_radius=8, hover_color="#C73942"
        )
        button_3.place(x=643.0, y=650.0)

        button_4 = ctk.CTkButton(
            master, text="Edit", fg_color="#1A63A8", text_color="white",
            font=("LeagueSpartan", 20), command=edit_task, border_width=1.5,
            width=140, height=40, corner_radius=8, hover_color="#036BCC",
            state="disabled" if task_data[8] == "Completed" else "normal"
        )
        button_4.place(x=812.0, y=650.0)

        button_5 = ctk.CTkButton(
            master, text="Mark as Completed", fg_color="#6E5AC7", text_color="white",
            font=("LeagueSpartan", 20), command=mark_as_completed, border_width=1.5,
            width=240, height=40, corner_radius=8, state='disabled', hover_color="#7B60F3"
        )
        button_5.place(x=982.0, y=650.0)

        master.image = [button_3, button_4, button_5]

        button_image_6 = PhotoImage(
            file=relative_to_assets("button_6.png"))
        button_6 = Button(
            image=button_image_6,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: show_dashboard(master),
            relief="flat"
        )
        button_6.place(
            x=0.0,
            y=168.0,
            width=371.0,
            height=64.0
        )
        button_image_hover_6 = PhotoImage(
            file=relative_to_assets("button_hover_1.png"))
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
            relief="flat"
        )
        button_7.place(
            x=0.0,
            y=265.0,
            width=371.0,
            height=64.0
        )
        button_image_hover_7 = PhotoImage(
            file=relative_to_assets("button_hover_2.png"))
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
            command=lambda: show_th1(master),
            relief="flat"
        )
        button_8.place(
            x=0.0,
            y=353.0,
            width=371.0,
            height=64.0
        )
        button_image_hover_8 = PhotoImage(
            file=relative_to_assets("button_hover_3.png"))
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

        button_image_9 = PhotoImage(
            file=relative_to_assets("button_9.png"))
        button_9 = Button(
            image=button_image_9,
            borderwidth=0,
            highlightthickness=0,
            command=lambda: show_settings1(master),
            relief="flat"
        )
        button_9.place(
            x=0.0,
            y=445.0,
            width=371.0,
            height=64.0
        )
        button_image_hover_9 = PhotoImage(
            file=relative_to_assets("button_hover_4.png"))
        def button_9_hover(e):
            button_9.config(
                image=button_image_hover_9
            )
        def button_9_leave(e):
            button_9.config(
                image=button_image_9
            )
        button_9.bind('<Enter>', button_9_hover)
        button_9.bind('<Leave>', button_9_leave)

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

    except Exception as e:
        messagebox.showerror("Error", f"Failed to load task: {str(e)}")
        show_task_list(master)
