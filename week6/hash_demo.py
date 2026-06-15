import hashlib

message = "BIT4138 Secure Message"

# Create SHA-256 hash
hash_object = hashlib.sha256(message.encode())
hash_value = hash_object.hexdigest()

print("=== SHA-256 HASHING ===")
print("Original Message:", message)
print("Hash Value:", hash_value)

# Simulate tampering
tampered_message = "BIT4138 Secure Msg"

tampered_hash = hashlib.sha256(tampered_message.encode()).hexdigest()

print("\n=== TAMPERING CHECK ===")
print("Tampered Message:", tampered_message)
print("Tampered Hash:", tampered_hash)

if hash_value == tampered_hash:
    print("\nStatus: Data NOT altered")
else:
    print("\nStatus: Data HAS been altered")
