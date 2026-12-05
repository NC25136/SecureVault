import os
from Crypto.Random import get_random_bytes

KEY_FOLDER = "keys"
KEY_FILE = os.path.join(KEY_FOLDER, "secret.key")


def generate_key():
    """Create a new 256-bit AES key, but never overwrite an existing key."""
    os.makedirs(KEY_FOLDER, exist_ok=True)

    if os.path.exists(KEY_FILE):
        raise FileExistsError(
            "An encryption key already exists. It was not replaced."
        )

    key = get_random_bytes(32)

    with open(KEY_FILE, "xb") as file:
        file.write(key)

    return key


def load_key():
    """Load the existing AES key."""
    if not os.path.exists(KEY_FILE):
        raise FileNotFoundError(
            "Encryption key not found. Run 'python3 key_manager.py' first."
        )

    with open(KEY_FILE, "rb") as file:
        key = file.read()

    if len(key) != 32:
        raise ValueError("The encryption key is invalid. It must be 32 bytes.")

    return key


if __name__ == "__main__":
    try:
        generate_key()
        print("Encryption key generated successfully!")
        print("Keep keys/secret.key private and make a secure backup.")
    except FileExistsError as error:
        print(error)
