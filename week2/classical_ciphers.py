def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


def vigenere_encrypt(text, key):
    result = ""
    key = key.lower()
    k = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[k % len(key)]) - 97
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
            k += 1
        else:
            result += char
    return result


def vigenere_decrypt(text, key):
    result = ""
    key = key.lower()
    k = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[k % len(key)]) - 97
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base - shift) % 26 + base)
            k += 1
        else:
            result += char
    return result


# TEST
message = "BIT4138 Cryptography"

print("=== CAESAR CIPHER ===")
enc = caesar_encrypt(message, 3)
print("Encrypted:", enc)
print("Decrypted:", caesar_decrypt(enc, 3))

print("\n=== VIGENERE CIPHER ===")
key = "secure"
venc = vigenere_encrypt(message, key)
print("Encrypted:", venc)
print("Decrypted:", vigenere_decrypt(venc, key))
