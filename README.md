# 🔐 SecureVault

**SecureVault** is a Python desktop application for encrypting and decrypting files with **AES-256 in Galois/Counter Mode (GCM)**. It uses a Tkinter graphical interface and records basic application activity in a local log.

> Educational project: use it to learn about file encryption. Keep your encryption key private and maintain a secure backup. If the key is lost, files encrypted with it cannot be recovered.

## Features

- AES-256 encryption using AES-GCM
- Authenticated decryption (detects an incorrect key or modified encrypted data)
- Local encryption-key generation and management
- Tkinter graphical user interface
- File selection and processing status
- Local activity logs

## Technology

- Python 3
- Tkinter (included with many Python installations)
- PyCryptodome

## Requirements

- Python 3.10 or newer
- Tkinter available in your Python installation

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/NC25136/SecureVault.git
   cd SecureVault
   ```

2. (Recommended) Create and activate a virtual environment:

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the required package:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

   On Windows, use `py -m pip install -r requirements.txt` if `python3` is not available.

## First-time setup

Generate your personal encryption key once:

```bash
python3 key_manager.py
```

This creates `keys/secret.key`. The program will not overwrite an existing key.

**Important security notes:**
- Never upload or share `keys/secret.key`.
- Back it up securely. Without the original key, encrypted files cannot be decrypted.
- Do not run key generation again to replace a key that has already encrypted files.
- The `.gitignore` file excludes the `keys/` folder from Git.

## Run the application

```bash
python3 main.py
```

## How encryption works

SecureVault generates a random nonce for each encryption operation and uses AES-GCM to encrypt and authenticate the file. The encrypted output stores the nonce, authentication tag, and ciphertext. During decryption, the authentication tag is verified before the decrypted data is saved.

Encrypted files are saved in `encrypted_files/` when the application is run from the project directory. Decrypted files are saved beside the encrypted file with the `.decrypted` suffix.

## Project structure

```text
SecureVault/
├── main.py
├── encryption.py
├── key_manager.py
├── logger.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── encrypted_files/
│   └── .gitkeep
├── logs/
│   └── .gitkeep
└── keys/                 # created locally; excluded from Git
    └── secret.key
```

## Developers

- Student ID: NC25136
- Student ID: NC25063
- Project: File Encryption & Decryption Tool

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
