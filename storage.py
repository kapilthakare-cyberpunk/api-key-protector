import keyring
import json
import os

SERVICE_NAME = "APIKeyProtector"
INDEX_FILE = os.path.expanduser("~/.api_key_index.json")

def _load_index():
    if not os.path.exists(INDEX_FILE):
        return []
    try:
        with open(INDEX_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []

def _save_index(index):
    try:
        with open(INDEX_FILE, "w") as f:
            json.dump(index, f)
    except Exception as e:
        print(f"Error saving index: {e}")

def save_key(provider, key_name, api_key):
    account_name = f"{provider} - {key_name}"
    try:
        # Save to Keychain
        keyring.set_password(SERVICE_NAME, account_name, api_key)
        
        # Update Index
        index = _load_index()
        if account_name not in index:
            index.append(account_name)
            _save_index(index)
        return True
    except Exception as e:
        print(f"Error saving to Keychain: {e}")
        return False

def get_indexed_keys():
    """Returns a list of all saved account names."""
    return _load_index()

def get_key(account_name):
    """Retrieves a key from the Keychain."""
    return keyring.get_password(SERVICE_NAME, account_name)

def delete_key(account_name):
    """Removes a key from Keychain and the local index."""
    try:
        # Remove from Keychain
        keyring.delete_password(SERVICE_NAME, account_name)
        
        # Remove from Index
        index = _load_index()
        if account_name in index:
            index.remove(account_name)
            _save_index(index)
        return True
    except Exception as e:
        print(f"Error deleting key: {e}")
        return False
