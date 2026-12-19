import string

alphabet = "abcdefghijklmnopqrstuvwxyz"

def decrypt(ciphertext, key):
    plaintext = ""
    for character in ciphertext:
        if 65 <= ord(character) <= 90:
            i = key.upper().index(character)
            original_char = chr(ord(alphabet[i]) - 32)
            plaintext += original_char
            key = key[1:] + key[0]
        elif 97 <= ord(character) <= 122: 
            i = key.index(character)
            plaintext += alphabet[i]
            key = key[1:] + key[0]
        else:
            plaintext += character
            
    return plaintext

def crack(ciphertext):
    for start in range(1, 26):
        possible_key = alphabet[start:] + alphabet[:start]
        decrypted = decrypt(ciphertext, possible_key)
        if "{" in decrypted and "}" in decrypted:
            print(f"[+] Clave encontrada (shift {start}): {decrypted}")

crack("xcqv{gvyavn_zvztv_etvtddlnxcgy}")
