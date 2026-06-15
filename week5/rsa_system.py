from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate RSA key pair
key = RSA.generate(2048)

private_key = key
public_key = key.publickey()

message = b"BIT4138 RSA Secure Message"

# Encrypt with public key
cipher = PKCS1_OAEP.new(public_key)
encrypted = cipher.encrypt(message)

# Decrypt with private key
decipher = PKCS1_OAEP.new(private_key)
decrypted = decipher.decrypt(encrypted)

print("=== RSA ENCRYPTION ===")
print("Public Key:", public_key.export_key())

print("\nEncrypted Message:", encrypted)

print("\n=== RSA DECRYPTION ===")
print("Decrypted Message:", decrypted.decode())
