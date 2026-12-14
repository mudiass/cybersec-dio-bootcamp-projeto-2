"""Demonstrate Fernet encryption using in-memory fictional content only."""

from cryptography.fernet import Fernet


def generate_key() -> bytes:
    return Fernet.generate_key()


def encrypt_sample(plaintext: bytes, key: bytes) -> bytes:
    return Fernet(key).encrypt(plaintext)


def main() -> None:
    sample = b"Fictional lab data; no files are read or changed."
    key = generate_key()
    encrypted = encrypt_sample(sample, key)
    print(f"Encrypted fictional sample in memory ({len(encrypted)} bytes).")
    print("No files were read, created, or modified.")


if __name__ == "__main__":
    main()
