import customtkinter as ctk
from storage import get_indexed_keys, get_key, delete_key
import pyperclip

class ManagerWindow(ctk.CTkToplevel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.title("API Key Manager")
        self.geometry("500x400")
        self.attributes("-topmost", True)

        self.label = ctk.CTkLabel(self, text="Saved API Keys", font=ctk.CTkFont(size=20, weight="bold"))
        self.label.pack(pady=20)

        self.scrollable_frame = ctk.CTkScrollableFrame(self, label_text="Keys")
        self.scrollable_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.refresh_list()

    def refresh_list(self):
        # Clear existing rows
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        keys = get_indexed_keys()
        if not keys:
            ctk.CTkLabel(self.scrollable_frame, text="No keys saved yet.").pack(pady=20)
            return

        for account_name in keys:
            self.create_key_row(account_name)

    def create_key_row(self, account_name):
        row_frame = ctk.CTkFrame(self.scrollable_frame)
        row_frame.pack(fill="x", pady=5, padx=5)

        name_label = ctk.CTkLabel(row_frame, text=account_name, anchor="w")
        name_label.pack(side="left", padx=10, fill="x", expand=True)

        copy_button = ctk.CTkButton(row_frame, text="Copy", width=60, command=lambda: self.copy_key(account_name))
        copy_button.pack(side="left", padx=5)

        delete_button = ctk.CTkButton(row_frame, text="Delete", width=60, fg_color="red", hover_color="darkred", command=lambda: self.delete_key(account_name))
        delete_button.pack(side="left", padx=5)

    def copy_key(self, account_name):
        key = get_key(account_name)
        if key:
            pyperclip.copy(key)
            # You could add a temporary "Copied!" label here
            print(f"Copied {account_name} to clipboard.")

    def delete_key(self, account_name):
        if delete_key(account_name):
            self.refresh_list()
