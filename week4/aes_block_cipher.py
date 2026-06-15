from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

key = get_random_bytes(16)
cipher = AES.new(key, AES.MODE_EAX)

data = b"BIT4138 Advanced Cryptography"

ciphertext, tag = cipher.encrypt_and_digest(data)

print("=== AES ENCRYPTION ===")
print("Key:", key)
print("Ciphertext:", ciphertext)

decipher = AES.new(key, AES.MODE_EAX, cipher.nonce)
plaintext = decipher.decrypt(ciphertext)

print("\n=== AES DECRYPTION ===")
print("Plaintext:", plaintext.decode())
