import base64
from Crypto.Cipher import DES
from Crypto.Hash import SHA256
from Crypto.Util.Padding import unpad


def derive_key(passphrase: str) -> bytes:

    digest = SHA256.new(passphrase.encode('utf-8')).digest()
    return digest[:8]


def decrypt_data(encrypted_b64: str, passphrase: str) -> str:
    try:
        aes_key = derive_key(passphrase)
        iv = b'\x00' * 8

        cipher = DES.new(aes_key, DES.MODE_CBC, iv)
        encrypted_bytes = base64.b64decode(encrypted_b64)
        decrypted_padded = cipher.decrypt(encrypted_bytes)
        decrypted_data = unpad(decrypted_padded, DES.block_size)
        return decrypted_data.decode('utf-8')

    except Exception as e:
        print(f"decryption failed: {e}")
        return None


if __name__ == "__main__":
    MY_KEY = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    CIPHER_TEXT = "itZSqKcdrt4B1EMx09oKtTcr7AMCqWzgxjcbtANfB+rvxDW0AT0XhAwRZfpc/TM"

    result = decrypt_data(CIPHER_TEXT, MY_KEY)
    print(f"decrypted_str:{result}")