# StudPlan

StudPlan is a desktop study planner built with Python, CustomTkinter, and SQLite. It includes account sign-in, task management, priorities, due dates, and reminders.

## Requirements

- Python 3.10 or newer
- Windows, macOS, or Linux with Tk support

## Run on Windows

Open PowerShell in the project directory and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

If PowerShell does not allow activation, run the venv Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Run on macOS or Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Some Linux distributions require installing Tk separately (for example, `python3-tk`).

## Password reset email (optional)

The app can send password reset codes through Gmail SMTP. Set these environment variables before starting the app:

- `STUDPLAN_SMTP_EMAIL`: Gmail sender address
- `STUDPLAN_SMTP_APP_PASSWORD`: Gmail app password

Create a Gmail app password for this purpose; do not use or commit your normal account password. Without these variables, email-based password reset is unavailable. `.env.example` lists the variable names, but the app does not load `.env` files automatically.

## Data and project files

On first launch, the app creates `StudPlan.db` in the project directory. This database is local and ignored by Git. Keep a backup if you need to preserve local accounts and tasks. The `assets/` directory contains UI images used by the application and should be included when sharing the project.

## Known security limitation

Account PINs are currently stored as plain text in the local SQLite database. This is suitable only for a local prototype; use a password hashing approach before using the app with real accounts or distributing it broadly.
