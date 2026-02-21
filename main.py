import sys
from utils.crypto_utils import encrypt_file
from decrypt import decrypt_file


def menu():
    print("\n===== HYBRID FILE ENCRYPTION TOOL =====")
    print("1. Encrypt File")
    print("2. Decrypt File")
    print("3. Exit")
    return input("Enter your choice (1-3): ")


def main():
    while True:
        choice = menu()

        if choice == "1":
            infile = input("Enter path of file to encrypt: ").strip()
            outfile = input("Enter output file path (e.g., file.enc): ").strip()

            try:
                encrypt_file(infile, outfile, n=5, k=3)
                print("\n✅ File encrypted successfully!")
                print("AES key split into 5 shares (any 3 required).")
                print("Shares saved in 'shares/' folder as .txt files.")
            except Exception as e:
                print(f"❌ Encryption failed: {str(e)}")

        elif choice == "2":
            infile = input("Enter path of file to decrypt: ").strip()
            outfile = input("Enter output file path (e.g., file_recovered.jpg): ").strip()

            print("\nEnter paths of at least 3 share (.txt) files:")
            share_files = []

            for i in range(3):
                path = input(f"Enter path of share file {i+1}: ").strip()
                share_files.append(path)

            more = input("Add more share files? (y/n): ").lower()
            while more == "y":
                path = input("Enter path of additional share file: ").strip()
                share_files.append(path)
                more = input("Add another? (y/n): ").lower()

            try:
                decrypt_file(infile, outfile, share_files)
            except Exception as e:
                print(f"❌ Decryption failed: {str(e)}")

        elif choice == "3":
            print("Exiting... Goodbye!")
            sys.exit()

        else:
            print("Invalid choice! Please enter 1-3.")


if __name__ == "__main__":
    main()
