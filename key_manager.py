import os
from Crypto.Random import get_random_bytes

KEY_FOLDER = "keys"
KEY_FILE = os.path.join(KEY_FOLDER, "secret.key")


def generate_key():
    os.makedirs(KEY_FOLDER, exist_ok=True)

    key = get_random_bytes(32)  # 256-bit AES key

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    return key


def load_key():
    if not os.path.exists(KEY_FILE):
        raise FileNotFoundError("Encryption key not found.")

    with open(KEY_FILE, "rb") as file:
        return file.read()


if __name__ == "__main__":
    key = generate_key()
    print("Encryption key generated successfully!")
