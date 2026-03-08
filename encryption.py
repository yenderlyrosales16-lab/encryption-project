# Caesar Cipher
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        result += chr(ord(char) + shift)
    return result

def caesar_decrypt(text, shift):
    result = ""
    for char in text:
        result += chr(ord(char) - shift)
    return result


# Vigenere Cipher
def vigenere_encrypt(text, key):
    result = ""
    key_index = 0

    for char in text:
        shift = ord(key[key_index % len(key)]) % 26
        result += chr(ord(char) + shift)
        key_index += 1

    return result


# Test message
message = "password123"

print("Original:", message)

# Caesar
encrypted_caesar = caesar_encrypt(message, 3)
print("Caesar Encrypted:", encrypted_caesar)

decrypted_caesar = caesar_decrypt(encrypted_caesar, 3)
print("Caesar Decrypted:", decrypted_caesar)

# Vigenere
encrypted_vigenere = vigenere_encrypt(message, "key")
print("Vigenere Encrypted:", encrypted_vigenere)
