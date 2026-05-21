from pathlib import Path
from cryptography.fernet import Fernet


def decrypt_spec(challenge_dir: Path) -> str:
    key_path = challenge_dir / "crypto_key.txt"
    encrypted_path = challenge_dir / "encrypted_spec.txt"

    key = key_path.read_bytes().strip()
    encrypted_message = encrypted_path.read_bytes().strip()

    fernet = Fernet(key)
    decrypted_message = fernet.decrypt(encrypted_message)

    return decrypted_message.decode("utf-8")


def main():
    # Update this path if your assigned challenge folder is different.
    challenge_dir = Path("specifications\\smart_travel_planner\\challenge")

    if not challenge_dir.exists():
        raise FileNotFoundError(
            "Could not find a 'challenge' folder. "
            "Make sure decrypt.py is in the correct project folder."
        )

    decrypted_text = decrypt_spec(challenge_dir)
    print(decrypted_text)


if __name__ == "__main__":
    main()