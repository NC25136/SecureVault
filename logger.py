import os
from datetime import datetime

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "activity.log")


def log_activity(action, filename, status):
    os.makedirs(LOG_FOLDER, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(
            f"[{timestamp}] {action} | {filename} | {status}\n"
        )


def read_logs():
    os.makedirs(LOG_FOLDER, exist_ok=True)

    if not os.path.exists(LOG_FILE):
        return "No activities recorded yet."

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        return file.read()
