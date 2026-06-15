def xor_cipher(text, key):
    result = ""
    for i in range(len(text)):
        result += chr(ord(text[i]) ^ ord(key[i % len(key)]))
    return result

message = "BIT4138 Stream Cipher"
key = "key123"

encrypted = xor_cipher(message, key)
decrypted = xor_cipher(encrypted, key)

print("Original:", message)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
