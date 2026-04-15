DEFAULT_SHIFT = 3


def caesar_cipher(text, shift):
    """Encrypt or decrypt text using a Caesar cipher shift."""
    result = []

    for char in text:
        if char.isalpha():
            start = ord("A") if char.isupper() else ord("a")
            shifted = (ord(char) - start + shift) % 26
            result.append(chr(start + shifted))
        else:
            result.append(char)

    return "".join(result)


def get_shift():
    raw_shift = input(f"Enter shift number or press Enter for {DEFAULT_SHIFT}: ").strip()

    if not raw_shift:
        return DEFAULT_SHIFT

    try:
        return int(raw_shift)
    except ValueError:
        print("Invalid shift. Using default shift of 3.")
        return DEFAULT_SHIFT


def encrypt_text():
    original_text = input("Enter text to encrypt: ")
    shift = get_shift()
    encrypted_text = caesar_cipher(original_text, shift)

    print(f"Encrypted text: {encrypted_text}")


def decrypt_text():
    encrypted_text = input("Enter text to decrypt: ")
    shift = get_shift()
    decrypted_text = caesar_cipher(encrypted_text, -shift)

    print(f"Decrypted text: {decrypted_text}")


def main():
    while True:
        print("\nBasic Text Encryption/Decryption")
        print("1. Encrypt text")
        print("2. Decrypt text")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            encrypt_text()
        elif choice == "2":
            decrypt_text()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
