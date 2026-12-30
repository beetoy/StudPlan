import re
import sqlite3
import smtplib
import os
from pathlib import Path
from datetime import date, datetime, timedelta
from email.mime.text import MIMEText            #FOR SMTP
from email.mime.multipart import MIMEMultipart  #FOR SMTP

#Creates the users and tasks table if it does not exist/CREATE
def create_users_table():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                pin NUMERIC NOT NULL,
                username TEXT NOT NULL,
                LevelEduc TEXT
            )
        """)
        conn.commit()

def create_tasks_table():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    due_date TEXT NOT NULL,
                    priority TEXT NOT NULL,
                    reminder TEXT NOT NULL,
                    checklist TEXT NOT NULL,
                    status TEXT DEFAULT 'Unfinished',
                    created_at TEXT DEFAULT (datetime('now', 'localtime')),
                    FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        conn.commit()

DB_PATH = Path(__file__).parent / "StudPlan.db"


#CONNECTION STRING
def get_connection():
    return sqlite3.connect(DB_PATH)

create_users_table()
create_tasks_table()


#GET/SET USER_ID
current_user_id = None
def set_user_id(user_id):
    global current_user_id
    current_user_id = user_id
def get_user_id():
    return current_user_id


#AUTHENTICATION
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def register_user(email, pin, username):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            # Check if email already exists
            cursor.execute("SELECT 1 FROM users WHERE email = ?", (email,))
            if cursor.fetchone():
                return False, "Email already exists."
            
            # Check if username already exists
            cursor.execute("SELECT 1 FROM users WHERE username = ?", (username,))
            if cursor.fetchone():
                return False, "Username already exists."
            
            # Insert new user
            cursor.execute("INSERT INTO users (email, pin, username) VALUES (?, ?, ?)", (email, pin, username))
            conn.commit()
        return True, "Account created successfully."
    except sqlite3.IntegrityError as e:
        return False, f"Database error: {e}"
    
def authenticate_user(email, username, pin):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE (email = ? OR username = ?) AND pin = ?", (email, username, pin))
        result = cursor.fetchone()
        return result
    
def update_user_pin(email, new_pin):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET pin=? WHERE email=?", (new_pin, email))
        conn.commit()
        updated = cursor.rowcount > 0
    return updated

def send_otp_email(receiver_email, otp):
    sender_email = os.getenv("STUDPLAN_SMTP_EMAIL")
    app_password = os.getenv("STUDPLAN_SMTP_APP_PASSWORD")

    if not sender_email or not app_password:
        return False

    subject = "Your OTP Code"
    body = f"Your OTP code is: {otp}"

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, app_password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
        return True
    except (smtplib.SMTPException, OSError):
        return False


#INSERT
def save_task(user_id, title, description, due_date, priority, reminder, checklist):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
                    INSERT INTO tasks (user_id, title, description, due_date, priority, reminder, checklist)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """,(user_id, title, description, due_date, priority, reminder, str(checklist))
        )
        conn.commit()
    finally:
        if conn:
            conn.close()


#SELECT
def get_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE user_id = ? AND status = ? ORDER BY created_at DESC", (user_id, 'Unfinished'))
        return cursor.fetchall()
    finally:
        if conn:
            conn.close()

def get_task_by_id(task_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        return cursor.fetchone()
    finally:
        if conn:
            conn.close()

def get_tasks_by_priority(priority, user_id, status='Unfinished'):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
                    SELECT * FROM tasks 
                    WHERE priority = ? AND user_id = ? AND status = ? 
                    ORDER BY due_date ASC
                ''', (priority, user_id, status)
        )
        return cursor.fetchall()
    finally:
        if conn:
            conn.close()
def get_urgent_tasks(user_id):
    return get_tasks_by_priority('Urgent', user_id, 'Unfinished')
def get_important_tasks(user_id):
    return get_tasks_by_priority('Important', user_id, 'Unfinished')
def get_minimal_tasks(user_id):
    return get_tasks_by_priority('Minimal', user_id, 'Unfinished')

def get_overdue_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE user_id = ? AND status = ?",(user_id, 'Unfinished'))
        tasks = cursor.fetchall()
        now = datetime.now()
        overdue = []
        for task in tasks:
            due_date_str = task[4]

            try:
                due_date = datetime.strptime(due_date_str, "%Y-%m-%d %I:%M %p")
                if due_date < now:
                    overdue.append(task)
            except ValueError:
                print(f"Invalid due_date format: {due_date_str}")

        return overdue
    finally:
        if conn:
            conn.close()

def get_duetoday_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        today = datetime.now().date().isoformat()
        cursor.execute("""
                        SELECT * FROM tasks WHERE user_id = ? 
                        AND status = ? 
                        AND substr(due_date, 1, 10) = ? 
                        ORDER BY due_date
                    """,(user_id, 'Unfinished', today)
        )
        result = cursor.fetchall()
        return result
    finally:
        if conn:
            conn.close()

def get_duethisweek_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        today = date.today()
        start_of_week = today - timedelta(days=today.weekday())
        end_of_week = start_of_week + timedelta(days=6)
        cursor.execute(""" 
                        SELECT * FROM tasks
                        WHERE user_id = ?
                        AND status = ?
                        AND date(substr(due_date, 1, 10)) >= ?
                        AND date(substr(due_date, 1, 10)) <= ?
                        ORDER BY due_date
                    """,(user_id, 'Unfinished', start_of_week.isoformat(), end_of_week.isoformat())
        )
        result = cursor.fetchall()
        return result
    finally:
        if conn:
            conn.close()

def get_completed_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE user_id = ? AND status = ? ORDER BY due_date",(user_id, 'Completed'))
        result = cursor.fetchall()
        return result
    finally:
        if conn:
            conn.close()

def get_user_info(user_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT username, LevelEduc FROM users WHERE id = ?", (user_id,))
        return cursor.fetchone()  # returns tuple (username, LevelEduc)


#DELETE
def delete_task(task_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
    finally:
        if conn:
            conn.close()


#UPDATE
def update_task_status(task_id, status):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET status = ? WHERE id = ?", (status, task_id))
        conn.commit()
    finally:
        if conn:
            conn.close()

def update_task(task_id, title, description, due_date, priority, reminder, checklist):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
                    UPDATE tasks 
                    SET title=?, description=?, due_date=?, priority=?, reminder=?, checklist=?
                    WHERE id=?
                """,(title, description, due_date, priority, reminder, str(checklist), task_id)
        )
        conn.commit()
    finally:
        if conn:
            conn.close()

def update_user_info(user_id, username, LevelEduc):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Check if the username is already taken by another user
        cursor.execute("""
                    SELECT 1 FROM users
                    WHERE username = ? AND id != ?
                """, (username, user_id)
        )
        if cursor.fetchone():
            return False, "Username is already taken by another user."

        cursor.execute("""
                    UPDATE users
                    SET username = ?, LevelEduc = ?
                    WHERE id = ?
                """,(username, LevelEduc, user_id)
        )
        conn.commit()
        if cursor.rowcount == 0:
            return False, "User not found or no changes made."
        else:
            return True, "User information updated successfully."
    finally:
        if conn:
            conn.close()

def update_user_pin2(user_id, pin):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
                    UPDATE users
                    SET pin = ?
                    WHERE id = ?
                """,(pin, user_id)
        )
        conn.commit()
        return cursor.rowcount
    finally:
        if conn:
            conn.close()



#COUNT/SELECT
def count_completed_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM tasks WHERE user_id = ? AND status = ?",(user_id, 'Completed'))
        result = cursor.fetchone()
        return result[0] if result else 0
    finally:
        if conn:
            conn.close()

def count_duethisweek_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        today = datetime.now().date()
        week_later = today + timedelta(days=7)
        cursor.execute("""
                    SELECT COUNT(*) FROM tasks
                    WHERE user_id = ?
                    AND status = ?
                    AND date(substr(due_date, 1, 10)) >= ?
                    AND date(substr(due_date, 1, 10)) <= ?
                """,(user_id, 'Unfinished', today.isoformat(), week_later.isoformat())
        )
        result = cursor.fetchone()
        return result[0] if result else 0
    finally:
        if conn:
            conn.close()

def count_duetoday_tasks(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        today = datetime.now().date().isoformat()
        cursor.execute("SELECT COUNT(*) FROM tasks WHERE user_id = ? AND status = ? AND substr(due_date, 1, 10) = ?",(user_id, 'Unfinished', today))
        result = cursor.fetchone()
        return result[0] if result else 0
    finally:
        if conn:
            conn.close()
