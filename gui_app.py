import tkinter as tk
from tkinter import ttk
from utils.scoring import total_score


def check_password():
    password = password_entry.get()

    # Clear previous result
    result_var.set("")
    score_var.set("")
    feedback_box.config(state="normal")
    feedback_box.delete("1.0", tk.END)

    total, strength, feedback = total_score(password)

    # Update score & strength
    score_var.set(f"Score: {total} / 13")
    result_var.set(f"Strength: {strength}")

    # Color based on strength
    if strength == "Very Weak":
        result_label.config(foreground="red")
    elif strength == "Weak":
        result_label.config(foreground="orange")
    elif strength == "Medium":
        result_label.config(foreground="blue")
    else:  # Strong
        result_label.config(foreground="green")

    # Show feedback
    unique_feedback = []
    for msg in feedback:
        if msg and msg not in unique_feedback:
            unique_feedback.append(msg)

    if unique_feedback:
        for msg in unique_feedback:
            feedback_box.insert(tk.END, f"- {msg}\n")
    else:
        feedback_box.insert(tk.END, "Looks good! No suggestions.\n")

    feedback_box.config(state="disabled")


# ---------- Tkinter Setup ----------

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("500x350")
root.resizable(False, False)

# Main frame
main_frame = ttk.Frame(root, padding="15")
main_frame.pack(fill="both", expand=True)

# Title
title_label = ttk.Label(
    main_frame,
    text="Password Strength Checker",
    font=("Segoe UI", 16, "bold")
)
title_label.pack(pady=(0, 10))

# Password input
password_label = ttk.Label(main_frame, text="Enter Password:")
password_label.pack(anchor="w")

password_entry = ttk.Entry(main_frame, show="*", width=40)
password_entry.pack(fill="x", pady=5)

# Check button
check_button = ttk.Button(main_frame, text="Check Strength", command=check_password)
check_button.pack(pady=10)

# Score & strength labels
score_var = tk.StringVar()
result_var = tk.StringVar()

score_label = ttk.Label(main_frame, textvariable=score_var, font=("Segoe UI", 10))
score_label.pack()

result_label = ttk.Label(main_frame, textvariable=result_var, font=("Segoe UI", 12, "bold"))
result_label.pack(pady=(5, 10))

# Feedback area
feedback_label = ttk.Label(main_frame, text="Feedback:")
feedback_label.pack(anchor="w")

feedback_box = tk.Text(main_frame, height=8, wrap="word")
feedback_box.pack(fill="both", expand=True)
feedback_box.config(state="disabled")

# Allow pressing Enter to trigger check
def on_enter(event):
    check_password()

password_entry.bind("<Return>", on_enter)

# Start the app
root.mainloop()
