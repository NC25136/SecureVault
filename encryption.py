import os
from Crypto.Cipher import AES
from key_manager import load_key

OUTPUT_FOLDER = "encrypted_files"


def encrypt_file(file_path):
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    key = load_key()

    with open(file_path, "rb") as file:
        data = file.read()

    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(data)

    output_path = os.path.join(
        OUTPUT_FOLDER,
        os.path.basename(file_path) + ".enc"
    )

    with open(output_path, "wb") as file:
        file.write(cipher.nonce)
        file.write(tag)
        file.write(ciphertext)

    return output_path


def decrypt_file(file_path):
    key = load_key()

    with open(file_path, "rb") as file:
        nonce = file.read(16)
        tag = file.read(16)
        ciphertext = file.read()

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    data = cipher.decrypt_and_verify(ciphertext, tag)

    output_path = file_path[:-4] + ".decrypted"

    with open(output_path, "wb") as file:
        file.write(data)

    return output_path
