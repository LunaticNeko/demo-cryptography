'''
01219325 Software Development Security
Cryptography Lab Activities
1: Caesar Cipher

Chawanat Nakasan
Department of Computer Engineering, Kasetsart University
MIT License

A program to demonstrate a simple Caesar cipher.

This program is intended to provide a template to the subsequent lab
activities, which will follow a similar structure.

This file is provided as a demo file. But, if it would have instructions,
it would have been as follows:

Instructions:
1. Implement the encrypt and decrypt functions to perform a Caesar cipher.
2. The functions must follow the provided function signatures.

'''

import doctest

def encrypt(plaintext: str, key: int, alphabet: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ") -> str:
    '''
    Encrypts the given plaintext using a Caesar cipher with the specified key.

    Parameters:
        plaintext (str): The text to be encrypted.
        key (int): The number of positions to shift each letter.
        alphabet (str): The alphabet used for the cipher.

    Returns:
        str: The resulting ciphertext.

    >>> encrypt("Hello, World!", 3)
    'Khoor, Zruog!'
    >>> encrypt("umapyoi umapyoi", 5)
    ''zrfudtn zrfudtn''
    '''
    ciphertext = ""
    for char in plaintext:
        if char.upper() in alphabet:
            is_upper = char.isupper()
            index = alphabet.index(char.upper())
            shifted_index = (index + key) % len(alphabet)
            new_char = alphabet[shifted_index]
            if not is_upper:
                new_char = new_char.lower()
            ciphertext += new_char
        else:
            ciphertext += char  # Non-alphabet characters are added unchanged
    return ciphertext

def decrypt(ciphertext: str, key: int, alphabet: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ") -> str:
    '''
    Decrypts the given ciphertext using a Caesar cipher with the specified key.

    Parameters:
        ciphertext (str): The text to be decrypted.
        key (int): The number of positions to shift each letter back.
        alphabet (str): The alphabet used for the cipher.

    Returns:
        str: The resulting plaintext.

    >>> decrypt("Khoor, Zruog!", 3)
    'Hello, World!'
    '''
    plaintext = ""
    for char in ciphertext:
        if char.upper() in alphabet:
            is_upper = char.isupper()
            index = alphabet.index(char.upper())
            shifted_index = (index - key) % len(alphabet)
            new_char = alphabet[shifted_index]
            if not is_upper:
                new_char = new_char.lower()
            plaintext += new_char
        else:
            plaintext += char  # Non-alphabet characters are added unchanged
    return plaintext

# Bonus Task: Implement a rot13 function using ONLY encrypt

def main():
    # Example usage
    key = 3
    plaintext = "Hello, World!"
    print(f"Plaintext: {plaintext}")
    
    ciphertext = encrypt(plaintext, key)
    print(f"Ciphertext: {ciphertext}")
    
    decrypted_text = decrypt(ciphertext, key)
    print(f"Decrypted Text: {decrypted_text}")

if __name__ == "__main__":
    doctest.testmod()
    main()

