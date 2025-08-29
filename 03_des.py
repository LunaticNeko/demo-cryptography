'''
01219325 Software Development Security
Cryptography Lab Activities
3: Data Encryption Standard (DES) using PyCryptodome

Chawanat Nakasan
Department of Computer Engineering, Kasetsart University
MIT License

This is a demo lab. The code is for demonstration purpose only.

Instructions:
1. Install PyCryptodome package if not already installed:
   pip install pycryptodome
2. Implement DES encryption and decryption functions using PyCryptodome.
3. Test the functions with provided test cases.

Verification and Validation:
1. Program will be assumed to be run in CLI mode.
2. Program must handle all exceptions. In case of exception, the program must skip the test case
   and continue to the next test case.

Note: Doctest is correct but not necessarily complete.

Note: DES is considered weak by modern standards and should not be used for secure applications.
'''

import doctest
from Crypto.Cipher import DES
from binascii import unhexlify, hexlify

def pad(text):
    """Pad text to be multiple of 8 bytes for DES.

    Standard padding scheme: PKCS#5/PKCS#7
    1. Calculate the number of padding bytes needed to make the text a multiple of 8 bytes.
    2. Append that many bytes, each with the value of the number of padding bytes.
    3. If the text is already a multiple of 8 bytes, append 8 bytes of value 8.

    >>> pad(b'YELLOW SUBMARINE')
    b'YELLOW SUBMARINE\\x08\\x08\\x08\\x08\\x08\\x08\\x08\\x08'
    >>> pad(b'HELLO')
    b'HELLO\\x03\\x03\\x03'
    """
    padding_len = 8 - (len(text) % 8)
    padding = bytes([padding_len] * padding_len)
    return text + padding

def unpad(text):
    """Remove padding from text.

    >>> unpad(b'YELLOW SUBMARINE\\x08\\x08\\x08\\x08\\x08\\x08\\x08\\x08')
    b'YELLOW SUBMARINE'
    >>> unpad(b'HELLO\\x03\\x03\\x03')
    b'HELLO'
    """
    padding_len = text[-1]
    return text[:-padding_len]

def des_encrypt(plaintext, key):
    """Encrypt plaintext using DES with the given key.
    """
    des = DES.new(key, DES.MODE_ECB)
    padded_text = pad(plaintext)
    ciphertext = des.encrypt(padded_text)
    return ciphertext

def des_decrypt(ciphertext, key):
    """Decrypt ciphertext using DES with the given key.
    """
    des = DES.new(key, DES.MODE_ECB)
    padded_text = des.decrypt(ciphertext)
    plaintext = unpad(padded_text)
    return plaintext

if __name__ == "__main__":
    doctest.testmod()
    key = b'8bytekey'  # DES key must be exactly 8 bytes
    plaintext = b'TEST MESSAGE TEST MESSAGE'
    print("Plaintext:", plaintext)
    ciphertext = des_encrypt(plaintext, key)
    print("Ciphertext (hex):", hexlify(ciphertext).decode())
    decrypted_text = des_decrypt(ciphertext, key)
    print("Decrypted text:", decrypted_text)

