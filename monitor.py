import re
import time
import pyperclip
import threading

# Regex patterns for common API keys
PATTERNS = {
    "OpenAI": r"sk-[a-zA-Z0-9]{48}",
    "Anthropic": r"sk-ant-api03-[a-zA-Z0-9-_]{93}AA",
    "Gemini": r"AIzaSy[a-zA-Z0-9-_]{33}",
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    "Stripe": r"(?:sk|pk)_(?:test|live)_[0-9a-zA-Z]{24}",
    "Generic High Entropy": r"[a-zA-Z0-9]{32,64}" # Fallback for unknown but likely keys
}

class ClipboardMonitor(threading.Thread):
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        self.daemon = True
        self.last_clipboard_content = ""
        self.ignored_keys = set()
        self.saved_keys = set()
        self.running = True

    def run(self):
        while self.running:
            try:
                content = pyperclip.paste()
                if content and content != self.last_clipboard_content:
                    self.last_clipboard_content = content
                    self.check_content(content)
            except Exception as e:
                print(f"Monitor error: {e}")
            
            time.sleep(1)

    def check_content(self, content):
        content = content.strip()
        
        # Skip if already handled
        if content in self.ignored_keys or content in self.saved_keys:
            return

        for provider, pattern in PATTERNS.items():
            if re.match(pattern, content):
                print(f"Detected {provider} key!")
                self.callback(provider, content)
                return

    def stop(self):
        self.running = False

    def mark_as_saved(self, key):
        self.saved_keys.add(key)

    def mark_as_ignored(self, key):
        self.ignored_keys.add(key)
