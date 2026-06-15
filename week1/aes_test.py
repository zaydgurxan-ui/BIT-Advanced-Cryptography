from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Generate secure random key
key = get_random_bytes(16)

# Create cipher object
cipher = AES.new(key, AES.MODE_EAX)

# Data to encrypt
data = b"BIT4138 Advanced Cryptography Test"

# Encrypt
nonce = cipher.nonce
ciphertext, tag = cipher.encrypt_and_digest(data)

print("=== AES ENCRYPTION ===")
print("Key:", key)
print("Ciphertext:", ciphertext)

# Decryption
cipher2 = AES.new(key, AES.MODE_EAX, nonce=nonce)
plaintext = cipher2.decrypt(ciphertext)

print("\n=== DECRYPTION ===")
print("Plaintext:", plaintext.decode())
