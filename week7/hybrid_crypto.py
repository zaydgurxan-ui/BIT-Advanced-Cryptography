from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib

# Original message
message = b"BIT4138 Secure Hybrid System"

# =========================
# HASHING (Integrity Check)
# =========================
original_hash = hashlib.sha256(message).hexdigest()

# =========================
# AES ENCRYPTION
# =========================
key = get_random_bytes(16)
cipher = AES.new(key, AES.MODE_EAX)

ciphertext, tag = cipher.encrypt_and_digest(message)

print("=== ORIGINAL MESSAGE ===")
print(message.decode())

print("\n=== HASH VALUE ===")
print(original_hash)

print("\n=== AES ENCRYPTION ===")
print("Key:", key)
print("Ciphertext:", ciphertext)

# =========================
# DECRYPTION
# =========================
decipher = AES.new(key, AES.MODE_EAX, cipher.nonce)
decrypted = decipher.decrypt(ciphertext)

# Recalculate hash
new_hash = hashlib.sha256(decrypted).hexdigest()

print("\n=== AES DECRYPTION ===")
print(decrypted.decode())

print("\n=== INTEGRITY CHECK ===")

if original_hash == new_hash:
    print("Status: Data is VALID (not altered)")
else:
    print("Status: Data is CORRUPTED or ALTERED")
