# AI API Key Manager

## About
AI API Key Manager is a high-utility productivity tool designed for developers and AI enthusiasts who frequently test various LLM models (OpenAI, Anthropic, Gemini, etc.). It eliminates the tedious and insecure practice of saving API keys in plain-text notes, saved messages, or chat histories. By automatically detecting keys when they are copied to the clipboard, the application provides a seamless one-click workflow to secure them directly in the macOS Keychain.

## Features
- Instant Capture: Automatically detects API keys the moment you copy them from a provider's dashboard.
- Zero-Hassle Security: Moves keys from your clipboard to the secure macOS Keychain—no plain-text storage.
- Unified Management: A central interface to view, copy, and delete keys for multiple AI providers.
- Productivity Focused: Saves time for users experimenting with different models by managing all credentials in one place.
- Native Integration: Lightweight system tray icon and native macOS security integration.

## Installation
The application requires Python 3.14 or later and Homebrew for Tcl/Tk support.

1. Install system dependencies:
```bash
brew install python-tk@3.14
```

2. Clone the repository and set up the environment:
```bash
git clone https://github.com/kapilthakare-cyberpunk/ai-api-key-manager.git
cd ai-api-key-manager
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
Launch the application using the provided script:
```bash
./launch.sh
```

Once running, simply copy an API key from any major AI provider. The manager will automatically prompt you to save it with a friendly label. Access your saved keys anytime via the 🔑 icon in your Mac's menu bar.

## Roadmap
- [ ] Exportable encrypted backups.
- [ ] Browser extension for even tighter dashboard integration.
- [ ] Support for broader developer secrets beyond AI keys.

## License
Distributed under the MIT License. See `LICENSE` for more information.
