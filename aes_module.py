from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64


# AES requires 16-byte key
KEY = b'Sixteen byte key'


def encrypt_aes(message):
    """
    Encrypt message using AES
    """
    cipher = AES.new(KEY, AES.MODE_ECB)

    encrypted_bytes = cipher.encrypt(
        pad(message.encode(), AES.block_size)
    )

    encrypted_text = base64.b64encode(encrypted_bytes).decode()

    return encrypted_text


def decrypt_aes(cipher_text):
    """
    Decrypt AES encrypted message
    """
    cipher = AES.new(KEY, AES.MODE_ECB)

    decoded_bytes = base64.b64decode(cipher_text)

    decrypted_bytes = unpad(
        cipher.decrypt(decoded_bytes),
        AES.block_size
    )

    return decrypted_bytes.decode()


if __name__ == "__main__":
    msg = input("Enter message: ")

    encrypted = encrypt_aes(msg)
    print("\nEncrypted:", encrypted)

    decrypted = decrypt_aes(encrypted)
    print("Decrypted:", decrypted)