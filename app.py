from sha_module import generate_hash
from aes_module import encrypt_aes, decrypt_aes
from rsa_module import (
    generate_keys,
    encrypt_rsa,
    decrypt_rsa
)
from digital_signature import (
    generate_signature,
    verify_signature
)


def main():

    # Generate RSA keys once
    generate_keys()

    while True:

        print("\n==============================")
        print(" CRYPTOGRAPHY TOOLKIT ")
        print("==============================")

        print("1. SHA-256 Hashing")
        print("2. AES Encryption")
        print("3. RSA Encryption")
        print("4. Digital Signature")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        # SHA
        if choice == "1":

            message = input("\nEnter message: ")

            hash_value = generate_hash(message)

            print("\nSHA-256 Hash:")
            print(hash_value)

        # AES
        elif choice == "2":

            message = input("\nEnter message: ")

            encrypted = encrypt_aes(message)

            print("\nEncrypted Message:")
            print(encrypted)

            decrypted = decrypt_aes(encrypted)

            print("\nDecrypted Message:")
            print(decrypted)

        # RSA
        elif choice == "3":

            message = input("\nEnter message: ")

            encrypted = encrypt_rsa(message)

            print("\nEncrypted Message:")
            print(encrypted)

            decrypted = decrypt_rsa(encrypted)

            print("\nDecrypted Message:")
            print(decrypted)

        # Digital Signature
        elif choice == "4":

            message = input("\nEnter message: ")

            signature, public_key = generate_signature(message)

            print("\nDigital Signature:")
            print(signature)

            verified = verify_signature(
                message,
                signature,
                public_key
            )

            if verified:
                print("\nSignature Verified Successfully")
            else:
                print("\nVerification Failed")

        elif choice == "5":

            print("\nExiting Program...")
            break

        else:
            print("\nInvalid Choice")


if __name__ == "__main__":
    main()