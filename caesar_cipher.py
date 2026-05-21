# Caesar Cipher Program

def encrypt(message, shift):
    """Encrypt a message using Caesar Cipher."""
    encrypted = ""
    for char in message:
        if char == " ":
            # Preserve spaces
            encrypted += " "
        elif char.isalpha():
            # Shift letter, keeping uppercase/lowercase
            base = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - base + shift) % 26 + base)
        else:
            # Keep other characters (numbers, punctuation) as-is
            encrypted += char
    return encrypted

def decrypt(message, shift):
    """Decrypt a message by reversing the shift."""
    return encrypt(message, -shift)

def run_cipher():
    """Main program loop for Caesar Cipher."""
    print("=" * 35)
    print("      Caesar Cipher Program")
    print("=" * 35)

    while True:
        print("\n1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")

        choice = input("\nChoose an option (1/2/3): ").strip()

        if choice == "1":
            message = input("Enter message: ")
            shift = int(input("Enter shift value: "))
            result = encrypt(message, shift)
            print(f"Encrypted message: {result}")

        elif choice == "2":
            message = input("Enter encrypted message: ")
            shift = int(input("Enter shift value used: "))
            result = decrypt(message, shift)
            print(f"Decrypted message: {result}")

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")

# Run the program
run_cipher()
