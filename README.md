# Caesar Cipher (Python)

A clean and tested implementation of the Caesar Cipher encryption and decryption algorithm written in Python.
This project was built as part of my Python learning journey, based on programming challenges from FreeCodeCamp and refactored into a reusable, tested Python package.

## Features

Encrypt and decrypt text using Caesar Cipher
Preserve punctuation, spaces, and numbers
Support uppercase and lowercase letters
Validates shift value (1–25)
Automated tests using pytest

## Project Structure

caesar-cipher/
│
├─ src/
│ ├─ **init**.py
│ └─ caesar.py
│
├─ tests/
│ ├─ **init**.py
│ └─ test_caesar.py
│
└─ README.md

## Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/caesar-cipher.git
cd caesar-cipher
```

## Usage

```python
from src import encrypt, decrypt

encrypted = encrypt("Hello, World!", 5)
print(encrypted)

decrypted = decrypt(encrypted, 5)
print(decrypted)
```

## Run Tests

Install dependencies:

```bash
pip install pytest

```

Run:

```bash
pytest

```

## Why this project?

This project focuses on:
clean function design
proper Python package structure
automated testing
refactoring learning exercises into reusable software components
