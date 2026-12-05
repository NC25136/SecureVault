import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os

from encryption import encrypt_file, decrypt_file
from logger import log_activity, read_logs


# ==============================
# APPLICATION SETTINGS
# ==============================

root = tk.Tk()
root.title("SecureVault | File Encryption System")
root.geometry("1050x700")
root.minsize(900, 600)
root.configure(bg="#101426")

BG = "#101426"
SIDEBAR = "#171E35"
CARD = "#202A45"
PURPLE = "#8B7CFF"
WHITE = "#FFFFFF"
GRAY = "#AAB2C8"


# ==============================
# FUNCTIONS
# ==============================

def select_file():
    file_path = filedialog.askopenfilename(
        title="Select a file"
    )

    if file_path:
        file_entry.delete(0, tk.END)
        file_entry.insert(0, file_path)
        status_label.config(text="File selected successfully")


def encrypt_selected():
    file_path = file_entry.get().strip()

    if not file_path or not os.path.isfile(file_path):
        messagebox.showerror("Error", "Please select a valid file.")
        return

    try:
        progress.start(10)
        root.update_idletasks()

        output = encrypt_file(file_path)
        log_activity("Encryption", os.path.basename(file_path), "Success")

        progress.stop()
        progress["value"] = 100

        status_label.config(text="Encryption completed successfully!")
        messagebox.showinfo(
            "Success",
            f"File encrypted successfully!\n\nSaved to:\n{output}"
        )

    except Exception as error:
        progress.stop()
        progress["value"] = 0
        messagebox.showerror("Encryption Error", str(error))
        status_label.config(text="Encryption failed")


def decrypt_selected():
    file_path = file_entry.get().strip()

    if not file_path or not os.path.isfile(file_path):
        messagebox.showerror("Error", "Please select a valid encrypted file.")
        return

    if not file_path.endswith(".enc"):
        messagebox.showerror("Error", "Please select a .enc file.")
        return

    try:
        progress.start(10)
        root.update_idletasks()

        output = decrypt_file(file_path)
        log_activity("Decryption", os.path.basename(file_path), "Success")

        progress.stop()
        progress["value"] = 100

        status_label.config(text="Decryption completed successfully!")
        messagebox.showinfo(
            "Success",
            f"File decrypted successfully!\n\nSaved to:\n{output}"
        )

    except Exception as error:
        progress.stop()
        progress["value"] = 0
        log_activity("Decryption", os.path.basename(file_path), "Failed")
        messagebox.showerror(
            "Decryption Error",
            "Unable to decrypt this file. Check your encryption key."
        )
        status_label.config(text="Decryption failed")


def show_logs():
    logs = read_logs()
    log_text.config(state="normal")
    log_text.delete("1.0", tk.END)
    log_text.insert(tk.END, logs)
    log_text.config(state="disabled")


def clear_selection():
    file_entry.delete(0, tk.END)
    progress.stop()
    progress["value"] = 0
    status_label.config(text="Ready")


# ==============================
# SIDEBAR
# ==============================

sidebar = tk.Frame(root, bg=SIDEBAR, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="🔐 SECUREVAULT",
    font=("Arial", 18, "bold"),
    fg=PURPLE,
    bg=SIDEBAR
).pack(pady=(35, 10))

tk.Label(
    sidebar,
    text="CYBERSECURITY TOOL",
    font=("Arial", 9, "bold"),
    fg=GRAY,
    bg=SIDEBAR
).pack(pady=(0, 45))

def sidebar_button(text, command):
    tk.Button(
        sidebar,
        text=text,
        command=command,
        font=("Arial", 11),
        bg=SIDEBAR,
        fg=WHITE,
        activebackground=CARD,
        activeforeground=PURPLE,
        relief="flat",
        anchor="w",
        padx=25,
        pady=14,
        cursor="hand2"
    ).pack(fill="x", padx=10, pady=3)


sidebar_button("🏠  Dashboard", clear_selection)
sidebar_button("🔒  Encrypt File", encrypt_selected)
sidebar_button("🔓  Decrypt File", decrypt_selected)
sidebar_button("📋  Activity Logs", show_logs)


# ==============================
# MAIN CONTENT
# ==============================

main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True, padx=30, pady=25)

tk.Label(
    main,
    text="Dashboard",
    font=("Arial", 25, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w")

tk.Label(
    main,
    text="Secure your files with AES-256 encryption.",
    font=("Arial", 11),
    fg=GRAY,
    bg=BG
).pack(anchor="w", pady=(5, 25))


# ==============================
# INFORMATION CARDS
# ==============================

cards = tk.Frame(main, bg=BG)
cards.pack(fill="x", pady=10)

for title, value in [
    ("ENCRYPTION", "AES-256"),
    ("SECURITY MODE", "GCM"),
    ("APPLICATION", "ACTIVE")
]:
    card = tk.Frame(cards, bg=CARD, padx=20, pady=20)
    card.pack(side="left", fill="both", expand=True, padx=6)

    tk.Label(
        card,
        text=title,
        font=("Arial", 9, "bold"),
        fg=GRAY,
        bg=CARD
    ).pack(anchor="w")

    tk.Label(
        card,
        text=value,
        font=("Arial", 17, "bold"),
        fg=PURPLE,
        bg=CARD
    ).pack(anchor="w", pady=(10, 0))


# ==============================
# FILE SELECTION PANEL
# ==============================

file_card = tk.Frame(main, bg=CARD, padx=25, pady=25)
file_card.pack(fill="x", pady=20)

tk.Label(
    file_card,
    text="FILE MANAGEMENT",
    font=("Arial", 13, "bold"),
    fg=WHITE,
    bg=CARD
).pack(anchor="w", pady=(0, 15))

file_entry = tk.Entry(
    file_card,
    font=("Arial", 11),
    bg="#11182B",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
file_entry.pack(fill="x", ipady=12, pady=8)

tk.Button(
    file_card,
    text="Browse Files",
    command=select_file,
    bg=PURPLE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=20,
    pady=10,
    cursor="hand2"
).pack(anchor="w", pady=10)


# ==============================
# ACTION BUTTONS
# ==============================

actions = tk.Frame(file_card, bg=CARD)
actions.pack(fill="x", pady=10)

tk.Button(
    actions,
    text="🔒  ENCRYPT FILE",
    command=encrypt_selected,
    bg="#6554D9",
    fg=WHITE,
    font=("Arial", 11, "bold"),
    relief="flat",
    padx=20,
    pady=14,
    cursor="hand2"
).pack(side="left", expand=True, fill="x", padx=(0, 8))

tk.Button(
    actions,
    text="🔓  DECRYPT FILE",
    command=decrypt_selected,
    bg="#237A70",
    fg=WHITE,
    font=("Arial", 11, "bold"),
    relief="flat",
    padx=20,
    pady=14,
    cursor="hand2"
).pack(side="left", expand=True, fill="x", padx=(8, 0))


# ==============================
# PROGRESS AND STATUS
# ==============================

tk.Label(
    main,
    text="PROCESSING STATUS",
    font=("Arial", 11, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w", pady=(10, 5))

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Custom.Horizontal.TProgressbar",
    troughcolor=CARD,
    background=PURPLE,
    thickness=12
)

progress = ttk.Progressbar(
    main,
    style="Custom.Horizontal.TProgressbar",
    mode="indeterminate",
    length=400
)
progress.pack(fill="x", pady=8)

status_label = tk.Label(
    main,
    text="Ready",
    font=("Arial", 10),
    fg=GRAY,
    bg=BG
)
status_label.pack(anchor="w")


# ==============================
# ACTIVITY LOG PANEL
# ==============================

tk.Label(
    main,
    text="RECENT ACTIVITY",
    font=("Arial", 11, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w", pady=(20, 8))

log_text = tk.Text(
    main,
    height=5,
    bg=CARD,
    fg=WHITE,
    font=("Consolas", 9),
    relief="flat",
    wrap="word"
)
log_text.pack(fill="both", expand=True)

log_text.insert(tk.END, read_logs())
log_text.config(state="disabled")


# ==============================
# START APPLICATION
# ==============================

root.mainloop()
