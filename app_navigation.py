def show_dashboard(master):
    from dashboard import create_dashboard_screen
    for widget in master.winfo_children():
        widget.destroy()
    create_dashboard_screen(master)

def show_task_list(master):
    from TaskCategory1 import create_tc1
    for widget in master.winfo_children():
        widget.destroy()
    create_tc1(master)

def show_add_task(master):
    from TaskCategory2 import create_tc2
    for widget in master.winfo_children():
        widget.destroy()
    create_tc2(master)

def show_task_details(master, task_id, back_screen=None):
    from TaskCategory3 import create_tc3
    for widget in master.winfo_children():
        widget.destroy()
    create_tc3(master, task_id, back_screen=back_screen)

def show_edit_task(master, task_id):
    from EditTaskCategory import create_tc4
    for widget in master.winfo_children():
        widget.destroy()
    create_tc4(master, task_id)

def show_th1(master):
    from th1 import create_th1
    for widget in master.winfo_children():
        widget.destroy()
    create_th1(master)

def show_th2(master):
    from th2 import create_th2
    for widget in master.winfo_children():
        widget.destroy()
    create_th2(master)

def show_th3(master):
    from th3 import create_th3
    for widget in master.winfo_children():
        widget.destroy()
    create_th3(master)

def show_settings1(master):
    from settings1 import create_settings1
    for widget in master.winfo_children():
        widget.destroy()
    create_settings1(master)

def show_settings3(master):
    from settings3 import create_settings3
    for widget in master.winfo_children():
        widget.destroy()
    create_settings3(master)

def show_settings4(master):
    from settings4 import create_settings4
    for widget in master.winfo_children():
        widget.destroy()
    create_settings4(master)

def show_signin(master):
    from signin import create_signin
    for widget in master.winfo_children():
        widget.destroy()
    create_signin(master)

def show_signup(master):
    from signup import create_signup
    for widget in master.winfo_children():
        widget.destroy()
    create_signup(master)

def show_forgot(master):
    from forgot import create_forgot
    for widget in master.winfo_children():
        widget.destroy()
    create_forgot(master) 

def show_overdue_tasks(master):
    from overdue_tasks import create_overdue_tasks_screen
    for widget in master.winfo_children():
        widget.destroy()
    create_overdue_tasks_screen(master) 