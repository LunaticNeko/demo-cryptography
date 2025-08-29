'''
01219325 Software Development Security
Cryptography Lab Activities
5: RSA Encryption, Decryption, Signing, and Verification

Chawanat Nakasan
Department of Computer Engineering, Kasetsart University
MIT License

Instructions:
1. Install PyCryptodome package if not already installed:
   pip install pycryptodome
2. Implement RSA encryption, decryption, signing, and verification using PyCryptodome.
3. Use the provided public and private keys for testing.
4. Once complete, your program will also accept command line arguments for testing too.

If you want to submit your work:
1. Encrypt this file (this Python program) using RSA with my public key.
2. Email the encrypted file to me.
3. I will decrypt it using my private key and run your solution.

Note that this exercise is ungraded.

Verification and Validation:
1. Program will be assumed to be run in CLI mode.
2. Program must handle all exceptions. In case of exception, the program must skip the test case
   and continue to the next test case.

Note: Doctest is correct but not necessarily complete.

'''

import doctest
from Crypto.PublicKey import RSA
from binascii import unhexlify, hexlify
import argparse

def rsa_encrypt(plaintext: bytes, public_key_pem: bytes) -> bytes:
    '''
    Encrypts the given plaintext using RSA encryption with the provided public key.

    Args:
        plaintext (bytes): The plaintext to be encrypted.
        public_key_pem (bytes): The public key in PEM format.

    Returns:
        bytes: The encrypted ciphertext.
    '''
    pass

def rsa_decrypt(ciphertext: bytes, private_key_pem: bytes) -> bytes:
    '''
    Decrypts the given ciphertext using RSA decryption with the provided private key.

    Args:
        ciphertext (bytes): The ciphertext to be decrypted.
        private_key_pem (bytes): The private key in PEM format.

    Returns:
        bytes: The decrypted plaintext.
    '''
    pass

def rsa_sign(message: bytes, private_key_pem: bytes) -> bytes:
    '''
    Signs the given message using RSA signing with the provided private key.

    Args:
        message (bytes): The message to be signed.
        private_key_pem (bytes): The private key in PEM format.

    Returns:
        bytes: The signature.
    '''
    pass

def rsa_verify(message: bytes, signature: bytes, public_key_pem: bytes) -> bool:
    '''
    Verifies the given signature using RSA verification with the provided public key.

    Args:
        message (bytes): The original message.
        signature (bytes): The signature to be verified.
        public_key_pem (bytes): The public key in PEM format.

    Returns:
        bool: True if the signature is valid, False otherwise.
    '''
    pass

def load_key_from_file(file_path: str) -> bytes:
    '''
    Loads an RSA key from a PEM file.

    Args:
        file_path (str): The path to the PEM file.

    Returns:
        bytes: The key in PEM format.
    '''
    try:
        with open(file_path, 'rb') as f:
            return f.read()
    except Exception as e:
        print(f"Key loading error: {e}")
        return b''

# No need to modify this
if __name__ == "__main__":
    # set up argparse
    parser = argparse.ArgumentParser(description="RSA Encryption, Decryption, Signing, and Verification")

    # mode, positional
    parser.add_argument("mode", choices=["encrypt", "decrypt", "sign", "verify"], help="Operation mode")

    # key, file name, argument -k
    parser.add_argument("-k", "--key", required=True, help="Path to the PEM key file")

    # input, file name, argument -i
    parser.add_argument("-i", "--input", required=True, help="Input file name")

    # signature, file name, argument -s, used only in verify mode
    parser.add_argument("-s", "--signature", help="Signature file name (required for verify mode)")

    args = parser.parse_args()

    # load key
    key_pem = load_key_from_file(args.key)
    if not key_pem:
        exit(1)
    # load input
    try:
        with open(args.input, 'rb') as f:
            input_data = f.read()
    except Exception as e:
        print(f"Input loading error: {e}")
        exit(1)
    if not input_data:
        exit(1)
    # perform operation based on mode
    if args.mode == "encrypt":
        ciphertext = rsa_encrypt(input_data, key_pem)
        if ciphertext:
            print(f"Ciphertext (hex): {hexlify(ciphertext).decode()}")
    elif args.mode == "decrypt":
        try:
            ciphertext = unhexlify(input_data)
        except Exception as e:
            print(f"Hex decoding error: {e}")
            exit(1)
        plaintext = rsa_decrypt(ciphertext, key_pem)
        if plaintext:
            print(f"Plaintext: {plaintext.decode()}")
    elif args.mode == "sign":
        signature = rsa_sign(input_data, key_pem)
        if signature:
            print(f"Signature (hex): {hexlify(signature).decode()}")
    elif args.mode == "verify":
        if not args.signature:
            print("Signature file is required for verify mode.")
            exit(1)
        try:
            with open(args.signature, 'rb') as f:
                signature_hex = f.read()
            signature = unhexlify(signature_hex)
        except Exception as e:
            print(f"Signature loading or hex decoding error: {e}")
            exit(1)
        is_valid = rsa_verify(input_data, signature, key_pem)
        print(f"Signature valid: {is_valid}")
    else:
        print("Invalid mode selected.")
        exit(1)
