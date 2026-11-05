# Ransomware Simulator

This project simulates the basic behavior of ransomware through file encryption, password verification, and file deletion mechanisms. It features a graphical interface built with Tkinter, designed to reproduce the appearance of a ransomware warning screen.

> **Disclaimer:** This project was developed strictly for educational purposes in a controlled environment. It demonstrates fundamental cybersecurity concepts and should only be executed using disposable test files. Do not use it on personal or production data.

## Overview

The application displays a warning window asking the user to enter a password to decrypt their files.

- **Submit password:** Attempts to decrypt the encrypted files.
- **Cancel:** Deletes the files targeted by the simulation.
- **Incorrect password:** Triggers the file deletion mechanism.

The graphical interface uses a dark terminal-inspired theme with green and red elements.

## Technologies

- **Python** - Main programming language.
- **Tkinter** - Graphical user interface.
- **Cryptography (Fernet)** - Symmetric encryption and decryption.

## Project Structure

```text
ransomware-simulator/
│
├── frame.py         # Graphical user interface
├── ransomware.py    # File encryption and decryption logic
└── README.md        # Project documentation
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/GhilesDjennad/ransomware-simulator.git
cd ransomware-simulator
```

### 2. Install dependencies

```bash
pip install cryptography
```

### 3. Run the application

```bash
python frame.py
```

## Password

The password configured in this educational demonstration is:

```text
ghiles
```

## Concepts Demonstrated

This project explores several fundamental cybersecurity concepts:

- Symmetric file encryption using Fernet.
- Password-based access verification.
- File handling and binary data manipulation in Python.
- Basic ransomware behavior simulation.
- GUI development with Tkinter.
- Separation of application logic and graphical interface.

## Security Considerations

This is a simplified educational simulation, not a production-ready security tool.

The implementation has several limitations:

- The encryption key is generated at runtime and is not persistently stored.
- The application does not implement secure key management.
- File selection is based on the current working directory.
- There is no recovery mechanism if the encryption key is lost.

**Always use a dedicated test directory containing disposable files. Never run this project in a directory containing important data.**

## Author

**Ghiles Djennad**

*Educational project - Python / Cybersecurity*