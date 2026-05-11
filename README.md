# 🔑 API Key Protector

A lightweight, exclusive macOS background application that automatically detects when an API key is copied to the clipboard, prompts you to categorize it, and securely saves it to your macOS Keychain.

## Features

- **Automatic Detection**: Monitors clipboard for OpenAI, Anthropic, Gemini, AWS, Stripe, and generic high-entropy keys.
- **Modern UI**: Dark-mode popup interface built with `customtkinter`.
- **macOS Keychain Integration**: Uses the `keyring` library to store secrets in your system's secure storage.
- **System Tray Access**: Quietly lives in your menu bar for quick access to your saved keys.
- **Key Manager**: View, copy, or delete your saved keys through a dedicated management window.
- **Safe & Private**: Your keys never touch plain text files and are never sent to a server.

## Installation

### Prerequisites

- macOS (Tested on Apple Silicon)
- Python 3.14+
- Homebrew (for `tcl-tk` support)

### Setup

1. **Install System Dependencies**:
   ```bash
   brew install python-tk@3.14
   ```

2. **Clone and Setup**:
   ```bash
   git clone <your-repo-url>
   cd api-key-protector
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Launch**:
   ```bash
   ./launch.sh
   ```

## Usage

1. **Copy a Key**: Whenever you copy a supported API key, a popup will appear.
2. **Save**: Enter a label (e.g., "Development") and click "Save to Keychain".
3. **Manage**: Click the 🔑 icon in your Menu Bar to open the Manager, where you can copy keys back to your clipboard or delete them.

## Security

- Secrets are stored exclusively in the **macOS Keychain**.
- The app uses a local JSON index (`~/.api_key_index.json`) to track *only the names* of your saved keys for listing in the UI.

## License

MIT
