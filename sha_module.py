import hashlib


def generate_hash(message):
    """
    Generate SHA-256 hash of a message
    """
    sha = hashlib.sha256()
    sha.update(message.encode())
    return sha.hexdigest()


if __name__ == "__main__":
    text = input("Enter message: ")
    print("\nSHA-256 Hash:")
    print(generate_hash(text))