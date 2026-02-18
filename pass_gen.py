import customtkinter as ctk
import secrets
import string
import pyperclip

# Set the visual theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class PasswordGenerator(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🔐 Password Shield")
        self.geometry("400x500")
        self.resizable(False, False)

        # --- UI Elements ---
        self.label = ctk.CTkLabel(self, text="Password Generator", font=("Arial", 24, "bold"))
        self.label.pack(pady=20)

        # Length Section (Label + Direct Entry)
        self.length_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.length_frame.pack(pady=5)

        self.len_label = ctk.CTkLabel(self.length_frame, text="Length (Min 8):", font=("Arial", 14))
        self.len_label.pack(side="left", padx=5)

        # Direct Entry for Length
        self.len_entry = ctk.CTkEntry(self.length_frame, width=50, justify="center")
        self.len_entry.insert(0, "16")
        self.len_entry.pack(side="left", padx=5)
        self.len_entry.bind("<KeyRelease>", self.update_from_entry)
        
        # Length Slider - Minimum strictly set to 8
        self.slider = ctk.CTkSlider(self, from_=8, to=64, command=self.update_from_slider)
        self.slider.set(16)
        self.slider.pack(pady=10)

        # Options
        self.symbol_var = ctk.BooleanVar(value=True)
        self.symbol_cb = ctk.CTkCheckBox(self, text="Include Symbols (@#$%!)", variable=self.symbol_var)
        self.symbol_cb.pack(pady=10)

        self.num_var = ctk.BooleanVar(value=True)
        self.num_cb = ctk.CTkCheckBox(self, text="Include Numbers (1234)", variable=self.num_var)
        self.num_cb.pack(pady=10)

        # Result Display
        self.result_entry = ctk.CTkEntry(self, placeholder_text="Your Password", width=300, justify="center")
        self.result_entry.pack(pady=20)

        # Buttons
        self.gen_button = ctk.CTkButton(self, text="Generate Password", command=self.generate)
        self.gen_button.pack(pady=5)

        self.copy_button = ctk.CTkButton(self, text="Copy to Clipboard", fg_color="transparent", border_width=2, command=self.copy_pass)
        self.copy_button.pack(pady=5)

    def update_from_slider(self, value):
        """Updates the entry box when slider moves"""
        self.len_entry.delete(0, 'end')
        self.len_entry.insert(0, str(int(value)))

    def update_from_entry(self, event):
        """Updates the slider when user types in the box"""
        try:
            val = int(self.len_entry.get())
            if 8 <= val <= 64:
                self.slider.set(val)
        except ValueError:
            pass 

    def generate(self):
        try:
            length = int(self.len_entry.get())
            # Enforce Minimum of 8
            if length < 8:
                length = 8
                self.len_entry.delete(0, 'end')
                self.len_entry.insert(0, "8")
                self.slider.set(8)
            # Cap the length for UI safety
            if length > 128: length = 128
        except ValueError:
            length = 16
            
        char_set = string.ascii_letters
        if self.num_var.get():
            char_set += string.digits
        if self.symbol_var.get():
            char_set += string.punctuation

        password = "".join(secrets.choice(char_set) for _ in range(length))
        
        self.result_entry.delete(0, 'end')
        self.result_entry.insert(0, password)

    def copy_pass(self):
        password = self.result_entry.get()
        if password:
            pyperclip.copy(password)
            self.copy_button.configure(text="Copied! ✅", fg_color="#2da44e")
            self.after(1500, lambda: self.copy_button.configure(text="Copy to Clipboard", fg_color="transparent"))

if __name__ == "__main__":
    app = PasswordGenerator()
    app.mainloop()