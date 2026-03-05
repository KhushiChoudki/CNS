import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_message(message: str, key: bytes):
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, message.encode(), None)
    return nonce + ciphertext

def decrypt_message(encrypted_data: bytes, key: bytes):
    aesgcm = AESGCM(key)
    nonce = encrypted_data[:12]
    ciphertext = encrypted_data[12:]
    return aesgcm.decrypt(nonce, ciphertext, None).decode()

if __name__ == "__main__":
    # Day 1: The "Hello World" of Encryption
    message = "SecretMessage"
    
    # Generate a random 256-bit key
    key = AESGCM.generate_key(bit_length=256)
    
    print(f"Original Message: {message}")
    
    # Encrypt
    encrypted = encrypt_message(message, key)
    print(f"Encrypted (Hex): {encrypted.hex()}")
    
    # Decrypt
    decrypted = decrypt_message(encrypted, key)
    print(f"Decrypted Message: {decrypted}")
    
    if message == decrypted:
        print("\n✅ Success! The 'Lock and Key' part of the VPN is working.")
