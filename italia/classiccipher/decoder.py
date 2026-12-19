#!/usr/bin/env python3

alphabet = "abcdefghijklmnopqrstuvwxyz"

def generateKey(x):
    start = x
    key = "".join([alphabet[start:], alphabet[0:start]])
    return key

def decrypt(ciphertext, key):
    plaintext = ""
    for k in range(len(ciphertext)):
        character = ciphertext[k]
        
        if ord(character) <= 90 and ord(character) >= 65: # Mayúsculas
            enc_lower = chr(ord(character) + 32)
            if enc_lower in key:
                i = key.index(enc_lower)
                original_char = chr(ord(alphabet[i]) - 32)
            else:
                original_char = character
            key = "".join([key[len(key)-1:], key[0:len(key)-1]])
            plaintext = "".join([plaintext, original_char])
            
        elif ord(character) <= 122 and ord(character) >= 97: # Minúsculas
            if character in key:
                i = key.index(character)
                original_char = alphabet[i]
            else:
                original_char = character
            key = "".join([key[len(key)-1:], key[0:len(key)-1]])
            plaintext = "".join([plaintext, original_char])
            
        else: # Símbolos, llaves, guiones bajos, etc.
            plaintext = "".join([plaintext, character])
            # Nota: El script original no rotaba la clave si el carácter no era letra.
            
    return plaintext

def main():
    ciphertext = "xcqv{gvyavn_zvztv_etvtddlnxcgy}"
    print(f"Texto cifrado: {ciphertext}\n")
    
    for x in range(1, 25):
        key = generateKey(x)
        plain = decrypt(ciphertext, key)
        print(f"x = {24 - x:2d} | Desplazamiento {x:2d} -> {plain}")

if __name__ == "__main__":
    main()