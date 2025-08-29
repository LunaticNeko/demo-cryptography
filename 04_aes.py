'''
01219325 Software Development Security
Cryptography Lab Activities
4: Advanced Encryption Standard (AES)

Chawanat Nakasan
Department of Computer Engineering, Kasetsart University
MIT License

Instructions:
1. Install PyCryptodome package if not already installed:
   pip install pycryptodome
2. Implement AES encryption and decryption functions using PyCryptodome.
3. Test the functions with provided test cases.

Verification and Validation:
1. Program will be assumed to be run in CLI mode.
2. Program must handle all exceptions. In case of exception, the program must skip the test case
   and continue to the next test case.

Note: Doctest is correct but not necessarily complete.

'''

import doctest
from Crypto.Cipher import AES
from binascii import unhexlify, hexlify

def pad(data):
    """Pad data to be multiple of 16 bytes using PKCS7 padding.

    Do not just copy from the DES exercise.
    In AES, the block size is 16 bytes, not 8 bytes.

    You might need to look up PKCS7 padding.

    # If you need to pad 4 bytes, append 0x04 0x04 0x04 0x04
    # which is basically 0x04 repeated 4 times
    >>> pad(b'0123456789AB')
    b'0123456789AB\\x04\\x04\\x04\\x04'
    
    # If you need to pad 11 bytes what do you do?
    >>> pad(b'HELLO')
    b'HELLO\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b'

    # If the data is already multiple of 16 bytes, you need to add a full block of padding
    >>> pad(b'0123456789ABCDEF')
    b'0123456789ABCDEF\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10'
    """
    pad_len = 16 - (len(data) % 16)
    return data + bytes([pad_len] * pad_len)

def unpad(data):
    """Remove PKCS7 padding.

    Do not just copy from the DES exercise.
    In AES, the block size is 16 bytes, not 8 bytes.

    You might need to look up PKCS7 padding.

    # If you have 4 bytes of padding, remove them
    >>> unpad(b'0123456789AB\\x04\\x04\\x04\\x04')
    b'0123456789AB'
    
    # If you have 11 bytes of padding, remove them
    >>> unpad(b'HELLO\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b\\x0b')
    b'HELLO'

    # If you have a full block of padding, remove it
    >>> unpad(b'0123456789ABCDEF\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10\\x10')
    b'0123456789ABCDEF'
    """
    pad_len = data[-1]
    return data[:-pad_len]

def aes_encrypt(plaintext, key):
    """Encrypt plaintext using AES in ECB mode.

    Key must be either 16, 24, or 32 bytes long.
    Plaintext will be padded to be multiple of 16 bytes.
    """
    cipher = AES.new(key, AES.MODE_ECB)
    padded_plaintext = pad(plaintext)
    ciphertext = cipher.encrypt(padded_plaintext)
    return ciphertext

def aes_decrypt(ciphertext, key):
    """Decrypt ciphertext using AES in ECB mode.

    Key must be either 16, 24, or 32 bytes long.
    Decrypted plaintext will be unpadded.
    """
    cipher = AES.new(key, AES.MODE_ECB)
    padded_plaintext = cipher.decrypt(ciphertext)
    plaintext = unpad(padded_plaintext)
    return plaintext

if __name__ == "__main__":
    doctest.testmod()
    key = b'0123456789abcdef'  # 16 bytes key for AES-128
    plaintext = b'TEST MESSAGE TEST MESSAGE'
    print("Plaintext:", plaintext)
    ciphertext = aes_encrypt(plaintext, key)
    print("Ciphertext (hex):", hexlify(ciphertext).decode())
    decrypted_text = aes_decrypt(ciphertext, key)
    print("Decrypted text:", decrypted_text)

