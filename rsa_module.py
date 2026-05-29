from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64
import os


KEY_FOLDER = "keys"


def generate_keys():
    """
    Generate RSA public/private keys
    """

    if not os.path.exists(KEY_FOLDER):
        os.makedirs(KEY_FOLDER)

    key = RSA.generate(2048)

    private_key = key.export_key()
    public_key = key.publickey().export_key()

    with open(f"{KEY_FOLDER}/private.pem", "wb") as private_file:
        private_file.write(private_key)

    with open(f"{KEY_FOLDER}/public.pem", "wb") as public_file:
        public_file.write(public_key)

    print("\nRSA Keys Generated Successfully")


def load_public_key():
    with open(f"{KEY_FOLDER}/public.pem", "rb") as file:
        return RSA.import_key(file.read())


def load_private_key():
    with open(f"{KEY_FOLDER}/private.pem", "rb") as file:
        return RSA.import_key(file.read())


def encrypt_rsa(message):
    """
    Encrypt message using RSA Public Key
    """

    public_key = load_public_key()

    cipher = PKCS1_OAEP.new(public_key)

    encrypted = cipher.encrypt(message.encode())

    return base64.b64encode(encrypted).decode()


def decrypt_rsa(cipher_text):
    """
    Decrypt RSA encrypted message
    """

    private_key = load_private_key()

    cipher = PKCS1_OAEP.new(private_key)

    decrypted = cipher.decrypt(
        base64.b64decode(cipher_text)
    )

    return decrypted.decode()


if __name__ == "__main__":

    generate_keys()

    msg = input("Enter message: ")

    encrypted = encrypt_rsa(msg)

    print("\nEncrypted:")
    print(encrypted)

    decrypted = decrypt_rsa(encrypted)

    print("\nDecrypted:")
    print(decrypted)