import customtkinter as ctk
from monitor import ClipboardMonitor
from storage import save_key
from manager_ui import ManagerWindow
import tkinter as tk
import rumps
import threading
import multiprocessing
import sys
import os

# Create a queue for communication between processes
event_queue = multiprocessing.Queue()

class AIAPIKeyManagerApp(ctk.CTk):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue
        self.title("AI API Key Manager")
        self.geometry("400x350")
        self.attributes("-topmost", True)
        self.withdraw()

        self.current_key = None
        self.current_provider = None
        self.manager_window = None

        # UI Components
        self.label = ctk.CTkLabel(self, text="New API Key Detected!", font=ctk.CTkFont(size=20, weight="bold"))
        self.label.pack(pady=(20, 10))

        self.key_display = ctk.CTkLabel(self, text="", font=ctk.CTkFont(family="Courier"))
        self.key_display.pack(pady=10)

        self.provider_label = ctk.CTkLabel(self, text="Provider:")
        self.provider_label.pack(pady=(10, 0))
        self.provider_entry = ctk.CTkEntry(self, placeholder_text="Provider Name")
        self.provider_entry.pack(pady=(0, 10), padx=20, fill="x")

        self.name_label = ctk.CTkLabel(self, text="Key Name (Label):")
        self.name_label.pack(pady=(10, 0))
        self.name_entry = ctk.CTkEntry(self, placeholder_text="e.g. My Production Key")
        self.name_entry.pack(pady=(0, 20), padx=20, fill="x")

        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.pack(pady=10)

        self.save_button = ctk.CTkButton(self.button_frame, text="Save to Keychain", command=self.on_save)
        self.save_button.grid(row=0, column=0, padx=10)

        self.ignore_button = ctk.CTkButton(self.button_frame, text="Ignore", fg_color="gray", hover_color="#555555", command=self.on_ignore)
        self.ignore_button.grid(row=0, column=1, padx=10)

        self.protocol("WM_DELETE_WINDOW", self.hide_window)
        
        # Start checking the queue
        self.check_queue()

    def check_queue(self):
        try:
            while not self.queue.empty():
                msg = self.queue.get_nowait()
                if msg['type'] == 'DETECTED':
                    self.show_popup(msg['provider'], msg['key'])
                elif msg['type'] == 'OPEN_MANAGER':
                    self.open_manager()
        except Exception:
            pass
        self.after(100, self.check_queue)

    def show_popup(self, provider, key):
        self.current_key = key
        self.current_provider = provider
        masked_key = key[:6] + "..." + key[-4:] if len(key) > 10 else "***"
        self.key_display.configure(text=masked_key)
        self.provider_entry.delete(0, tk.END)
        self.provider_entry.insert(0, provider)
        self.name_entry.delete(0, tk.END)
        self.deiconify()
        self.focus_force()

    def on_save(self):
        provider = self.provider_entry.get()
        name = self.name_entry.get() or "Default"
        if save_key(provider, name, self.current_key):
            if self.manager_window and self.manager_window.winfo_exists():
                self.manager_window.refresh_list()
            self.hide_window()

    def on_ignore(self):
        self.hide_window()

    def hide_window(self):
        self.withdraw()
        self.current_key = None
        self.current_provider = None

    def open_manager(self):
        if self.manager_window is None or not self.manager_window.winfo_exists():
            self.manager_window = ManagerWindow(self)
        else:
            self.manager_window.focus()
            self.manager_window.deiconify()

def run_gui_process(queue):
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    app = AIAPIKeyManagerApp(queue)
    app.mainloop()

class TrayApp(rumps.App):
    def __init__(self, queue):
        super(TrayApp, self).__init__("🔑")
        self.queue = queue
        self.menu = ["Manage Keys", None]

    @rumps.clicked("Manage Keys")
    def manage_keys(self, _):
        self.queue.put({'type': 'OPEN_MANAGER'})

if __name__ == "__main__":
    # Essential for macOS multiprocessing
    multiprocessing.freeze_support()
    
    # Create the event queue
    queue = multiprocessing.Queue()
    
    # Start the GUI process (Tkinter)
    gui_p = multiprocessing.Process(target=run_gui_process, args=(queue,), daemon=True)
    gui_p.start()
    
    # Start the monitor in a thread (within the main process)
    def monitor_callback(provider, key):
        queue.put({'type': 'DETECTED', 'provider': provider, 'key': key})
    
    monitor = ClipboardMonitor(monitor_callback)
    monitor.start()
    
    # Start the Rumps tray app (Main Thread)
    tray = TrayApp(queue)
    tray.run()
