import threading
from datetime import datetime, timedelta
from tkinter import messagebox
from database import update_task, get_tasks, get_user_id

REMINDER_OFFSETS = {
    "1 min": timedelta(minutes=1),
    "2 min": timedelta(minutes=2),
    "5 min": timedelta(minutes=5),
    "10 min": timedelta(minutes=10),
    "15 min": timedelta(minutes=15),
    "20 min": timedelta(minutes=20),
    "25 min": timedelta(minutes=25),
    "30 min": timedelta(minutes=30),
    "35 min": timedelta(minutes=35),
    "40 min": timedelta(minutes=40),
    "45 min": timedelta(minutes=45),
    "50 min": timedelta(minutes=50),
    "1 hour": timedelta(hours=1),
    "2 hours": timedelta(hours=2),
    "4 hours": timedelta(hours=4),
    "6 hours": timedelta(hours=6),
    "8 hours": timedelta(hours=8),
    "10 hours": timedelta(hours=10),
    "12 hours": timedelta(hours=12),
}
scheduled_timers = {}

def schedule_reminders(master):
    user_id = get_user_id()
    tasks = get_tasks(user_id)
    now = datetime.now()
    print(f"[DEBUG] Scheduling reminders at {now}")
    print(f"[DEBUG] Loaded tasks: {tasks}")
    for task in tasks:
        task_id = task[0]
        title = task[2]
        due_date_str = task[4]
        reminder = task[6]
        status = task[8]
        print(f"[DEBUG] Task: {title}, Due: {due_date_str}, Reminder: {reminder}")

        if task_id in scheduled_timers:
            scheduled_timers[task_id].cancel()
            print(f"[DEBUG] Cancelled previous timer for task: {title}")
            del scheduled_timers[task_id]

        if reminder and reminder != "None" and status == 'Unfinished':
            try:
                due_date = datetime.strptime(due_date_str, "%Y-%m-%d %I:%M %p")
                offset = REMINDER_OFFSETS.get(reminder)
                if not offset:
                    print(f"[DEBUG] No offset found for reminder: {reminder}")
                    continue

                notify_time = due_date - offset
                seconds_until_notify = (notify_time - now).total_seconds()
                print(f"[DEBUG] Will notify in {seconds_until_notify} seconds at {notify_time}")
                if seconds_until_notify > 0:
                    timer = threading.Timer(
                        seconds_until_notify,
                        lambda t_id=task_id, t_title=title, t_due=due_date_str: show_notification(master, t_id, t_title, t_due)
                    )
                    timer.start()
                    scheduled_timers[task_id] = timer
                elif due_date > now:
                    print(f"[DEBUG] Reminder time passed, showing now for {title}")
                    show_notification(master, task_id, title, due_date_str)
            except Exception as e:
                print(f"[DEBUG] Exception: {e}")
                continue

def show_notification(master, task_id, title, due_date_str):
    print(f"[DEBUG] Showing notification for task: {title}")
    messagebox.showinfo("!!!REMINDER!!!", f"REMINDER FOR TASK: {title}\n\nDue Date: {due_date_str}\n\nJUST DO IT!")
    from database import get_task_by_id, update_task
    task = get_task_by_id(task_id)
    if task:
        update_task(
            task_id,
            task[2],  # title
            task[3],  # description
            task[4],  # due_date
            task[5],  # priority
            "None",   # reminder
            task[7],  # checklist
        )
        print(f"[DEBUG] Reminder set to None for task: {title}")

def cancel_reminder(task_id):
    if task_id in scheduled_timers:
        timer = scheduled_timers[task_id]
        timer.cancel()
        print(f"[DEBUG] Cancelled reminder for task ID: {task_id}")
        del scheduled_timers[task_id]
    else:
        print(f"[DEBUG] No active reminder to cancel for task ID: {task_id}")

    # Update reminder to 'None' in the database
    from database import get_task_by_id, update_task
    task = get_task_by_id(task_id)
    if task:
        update_task(
            task_id,
            task[2],  # title
            task[3],  # description
            task[4],  # due_date
            task[5],  # priority
            "None",   # reminder
            task[7],  # checklist
        )
        print(f"[DEBUG] Set reminder to 'None' in database for task ID: {task_id}")
    else:
        print(f"[DEBUG] Task not found in database for task ID: {task_id}")