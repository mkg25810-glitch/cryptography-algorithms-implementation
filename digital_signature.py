from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import base64


def generate_signature(message):
    """
    Generate digital signature
    """

    key = RSA.generate(2048)

    private_key = key
    public_key = key.publickey()

    hash_obj = SHA256.new(message.encode())

    signature = pkcs1_15.new(private_key).sign(hash_obj)

    return (
        base64.b64encode(signature).decode(),
        public_key
    )


def verify_signature(message, signature, public_key):
    """
    Verify digital signature
    """

    try:
        hash_obj = SHA256.new(message.encode())

        pkcs1_15.new(public_key).verify(
            hash_obj,
            base64.b64decode(signature)
        )

        return True

    except:
        return False


if __name__ == "__main__":

    message = input("Enter message: ")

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