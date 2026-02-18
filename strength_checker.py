import tkinter as tk
import re

# --- LOGIC ---
def check_strength():
    password = entry.get()
    score = 0
    
    if len(password) >= 8: score += 1
    if re.search(r"\d", password): score += 1
    if re.search(r"[A-Z]", password): score += 1
    if re.search(r"[!@#$%^&*]", password): score += 1

    # Update visual feedback
    if score == 4:
        result_label.config(text="STATUS: SECURE [######]", fg="#00FF00") # Neon Green
    elif score == 3:
        result_label.config(text="STATUS: WARNING [###---]", fg="#FFFF00") # Yellow
    else:
        result_label.config(text="STATUS: VULNERABLE [#-----]", fg="#FF0000") # Red

# --- CYBER UI SETUP ---
root = tk.Tk()
root.title("Terminal: Password_Validator_v1.0")
root.geometry("400x300")
root.configure(bg="#0D0D0D") # Very Dark Grey/Black

# Custom Font Styles
cyber_font = ("Courier", 12, "bold")
header_font = ("Courier", 16, "bold")

# --- UI ELEMENTS ---
title = tk.Label(root, text="> CRYPTO_CHECKER", font=header_font, bg="#0D0D0D", fg="#00FF00")
title.pack(pady=20)

instruction = tk.Label(root, text="INPUT_KEY_FOR_ANALYSIS:", font=cyber_font, bg="#0D0D0D", fg="#00FF00")
instruction.pack()

# The Input Box (Styled for Dark Mode)
entry = tk.Entry(root, show="*", width=25, font=cyber_font, bg="#1A1A1A", fg="#00FF00", insertbackground="#00FF00", borderwidth=2)
entry.pack(pady=15)

# The Check Button (Hacker Style)
check_btn = tk.Button(root, text="[ START_SCAN ]", font=cyber_font, bg="#00FF00", fg="#0D0D0D", 
                      activebackground="#0D0D0D", activeforeground="#00FF00", command=check_strength)
check_btn.pack(pady=10)

# The Result Display
result_label = tk.Label(root, text="STATUS: AWAITING_INPUT", font=cyber_font, bg="#0D0D0D", fg="#00FF00")
result_label.pack(pady=30)

# Footer
footer = tk.Label(root, text="SYSTEM READY...", font=("Courier", 8), bg="#0D0D0D", fg="#444444")
footer.pack(side="bottom")

root.mainloop()