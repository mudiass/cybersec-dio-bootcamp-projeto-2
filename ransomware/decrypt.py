"""Demonstrate Fernet decryption using in-memory fictional content only."""

from cryptography.fernet import Fernet, InvalidToken

try:
    from .encrypt import encrypt_sample, generate_key
except ImportError:
    from encrypt import encrypt_sample, generate_key


def decrypt_sample(ciphertext: bytes, key: bytes) -> bytes:
    try:
        return Fernet(key).decrypt(ciphertext)
    except InvalidToken as error:
        raise ValueError("Invalid key or encrypted sample.") from error


def main() -> None:
    sample = b"Fictional lab data; no files are read or changed."
    key = generate_key()
    encrypted = encrypt_sample(sample, key)
    recovered = decrypt_sample(encrypted, key)
    print(f"Recovered fictional sample in memory ({len(recovered)} bytes).")
    print("No files were read, created, or modified.")


if __name__ == "__main__":
    main()
