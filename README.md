# API Key Protector

## About
API Key Protector is a macOS background utility designed to prevent accidental exposure of sensitive credentials. It monitors the system clipboard for various API key formats and provides a secure, interactive workflow to categorize and store them directly in the macOS Keychain. The application utilizes a multi-process architecture to ensure compatibility between system tray operations and graphical user interface elements on macOS.

## Features
- Automated Detection: Real-time monitoring for OpenAI, Anthropic, Gemini, AWS, Stripe, and high-entropy generic keys.
- Secure Storage: Direct integration with macOS Keychain via the keyring library.
- System Tray Integration: Background execution with a menu bar icon for quick access.
- Key Management: Comprehensive interface for viewing, copying, and deleting stored credentials.
- Privacy-First Design: Secrets are never stored in plain text and remain local to the user's machine.

## Installation
The application requires Python 3.14 or later and Homebrew for Tcl/Tk support.

1. Install system dependencies:
```bash
brew install python-tk@3.14
```

2. Clone the repository and set up the environment:
```bash
git clone https://github.com/kapilthakare-cyberpunk/api-key-protector.git
cd api-key-protector
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
Launch the application using the provided script:
```bash
./launch.sh
```

Once running, copy any supported API key format to your clipboard. A popup window will appear requesting a label for the key. Saved keys can be managed via the menu bar icon (Key icon).

## Roadmap
- [ ] Support for additional cloud provider key formats (Azure, Google Cloud).
- [ ] Optional sync with encrypted cloud backups.
- [ ] CLI interface for secret retrieval.

## License
Distributed under the MIT License. See `LICENSE` for more information.
