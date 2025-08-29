'''
01219325 Software Development Security
Cryptography Lab Activities
X: RSA Key Generation

Chawanat Nakasan
Department of Computer Engineering, Kasetsart University
MIT License

Instructions:
1. Use this program to generate RSA keys needed for the other exercises.

Note that this exercise is ungraded.

Note: Doctest is correct but not necessarily complete.

'''

import doctest
from Crypto.PublicKey import RSA
from binascii import unhexlify, hexlify
import argparse
import os

# initialize argparse

parser = argparse.ArgumentParser(description='Generate RSA keys.')
parser.add_argument('--bits', type=int, default=2048,
                    help='Key size in bits (default: 2048)')
parser.add_argument('--private', type=str, default='private.pem', 
                    help='Output file for private key (default: private.pem)')
parser.add_argument('--public', type=str, default='public.pem',
                    help='Output file for public key (default: public.pem)')
parser.add_argument('--force', action='store_true',
                    help='Overwrite existing files (default: False)')
args = parser.parse_args()
key_size = args.bits
private_key_file = args.private
public_key_file = args.public

# end argparse

# Key size must be at least 1024 bits and multiple of 256. Otherwise, raise ValueError.
if key_size < 1024 or key_size % 256 != 0:
    raise ValueError("Key size must be at least 1024 bits and a multiple of 256.")

# Check if file already exists. If so, raise FileExistsError.
if not args.force:
    if os.path.exists(private_key_file):
        raise FileExistsError(f"File {private_key_file} already exists. Use --force to overwrite.")
    if os.path.exists(public_key_file):
        raise FileExistsError(f"File {public_key_file} already exists. Use --force to overwrite.")

# Generate RSA key pair
key = RSA.generate(key_size)
private_key = key.export_key()
public_key = key.publickey().export_key()
with open(private_key_file, 'wb') as prv_file:
    prv_file.write(private_key)
with open(public_key_file, 'wb') as pub_file:
    pub_file.write(public_key)
print(f"Private key saved to {private_key_file}")
print(f"Public key saved to {public_key_file}")


