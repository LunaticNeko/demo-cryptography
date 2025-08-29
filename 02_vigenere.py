'''
01219325 Software Development Security
Cryptography Lab Activities
2: Vigenere Cipher

Chawanat Nakasan
Department of Computer Engineering, Kasetsart University
MIT License

Instructions:
1. Implement the encrypt and decrypt functions for the Vigenere cipher.
2. The functions must follow the provided function signatures.
3. Key is assumed to be uppercase where possible. You may convert it to uppercase on function call.
4. Key must use only characters from the alphabet. Raise ValueError if invalid key is provided.
5. Empty key is invalid. Raise ValueError if empty key is provided.
6. Preserve the case of letters where possible.
7. Characters not in the alphabet (see function parameters) must remain unchanged.
8. Clarification: Do not advance the key if the input character is not in the alphabet.

Verification and Validation:
1. Program will be assumed to be run in CLI mode.
2. Program must handle all exceptions. In case of exception, the program must skip the test case
   and continue to the next test case.

Note: Doctest is correct but not necessarily complete.

Note: In favor of cryptographic exercises later on (DES, AES, RSA), this exercise
      is intended to be additional experience on top of the previous Caesar cipher exercise.
      If time does not permit, skip to DES demo and AES exercise.

'''

import doctest

def test_key(key: str, alphabet: str) -> None:
    '''
    Tests if the key is valid, i.e., contains only characters from the alphabet and is not empty.

    Parameters:
        key (str): The key to be tested.
        alphabet (str): The alphabet used for the cipher.

    Raises:
        ValueError: If the key contains characters not in the alphabet.

    >>> test_key("ABC", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")  # Valid key

    >>> test_key("A1C", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")  # Invalid key
    Traceback (most recent call last):
        ...
    ValueError: Invalid character '1' in key.

    >>> test_key("", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")     # Empty key
    Traceback (most recent call last):
        ...
    ValueError: Key must not be empty.

    '''
    if len(key) == 0:
        raise ValueError("Key must not be empty.")
    for char in key:
        if char not in alphabet:
            raise ValueError(f"Invalid character '{char}' in key.")

def encrypt(plaintext: str, key: str, alphabet: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ") -> str:
    '''
    Encrypts the given plaintext using a Vigenere cipher with the specified key.

    Parameters:
        plaintext (str): The text to be encrypted.
        key (str): The key used for the cipher.
        alphabet (str): The alphabet used for the cipher.

    Returns:
        str: The resulting ciphertext.

    '''
    test_key(key.upper(), alphabet) # Validate key, per instruction #4
    key = key.upper() # Force uppercase key, per instruction #3

    ciphertext = ""

    # Recommended algorithm:
    # For each character in the plaintext:
    #  1. If the character is in the alphabet:
    #     a. Determine if the character is uppercase or lowercase.
    #     b. Find the index of the character in the alphabet.
    #     c. Find the index of the corresponding character in the key (repeating the key as necessary).
    #     d. Shift the plaintext character by the key character's index.
    #     e. Restore the case of the character if needed.
    #  2. If the character is not in the alphabet, add it unchanged.
    #
    # Performance Tips:
    # Use list and ''.join(list) for better performance. However, for this exercise,
    # performance is not graded.

    for char in plaintext:
        if char.upper() in alphabet:
            is_upper = char.isupper()
            index = alphabet.index(char.upper())
            shifted_index = (index + alphabet.index(key[len(ciphertext) % len(key)])) % len(alphabet)
            new_char = alphabet[shifted_index]
            if not is_upper:
                new_char = new_char.lower()
            ciphertext += new_char
        else:
            ciphertext += char  # Non-alphabet characters are added unchanged
    return ciphertext

def decrypt(ciphertext: str, key: str, alphabet: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ") -> str:
    '''
    Decrypts the given ciphertext using a Caesar cipher with the specified key.

    Parameters:
        ciphertext (str): The text to be decrypted.
        key (int): The number of positions to shift each letter back.
        alphabet (str): The alphabet used for the cipher.

    Returns:
        str: The resulting plaintext.

    '''
    test_key(key.upper(), alphabet) # Validate key, per instruction #4
    key = key.upper() # Force uppercase key, per instruction #3

    plaintext = ""

    for char in ciphertext:
        if char.upper() in alphabet:
            is_upper = char.isupper()
            index = alphabet.index(char.upper())
            shifted_index = (index - alphabet.index(key[len(plaintext) % len(key)])) % len(alphabet)
            new_char = alphabet[shifted_index]
            if not is_upper:
                new_char = new_char.lower()
            plaintext += new_char
        else:
            plaintext += char  # Non-alphabet characters are added unchanged
    return plaintext

def main():
    # Example usage
    key = "BBB"
    print(f"Key: {key}")

    plaintext = "Hello, World!"
    print(f"Plaintext: {plaintext}")
    
    ciphertext = encrypt(plaintext, key)
    print(f"Ciphertext: {ciphertext}")
    
    decrypted_text = decrypt(ciphertext, key)
    print(f"Decrypted Text: {decrypted_text}") 

    # Test with invalid key

    try:
        invalid_key = "A1C"
        print(f"Testing with invalid key: {invalid_key}")
        encrypt(plaintext, invalid_key)
    except ValueError as e:
        print(f"Caught an error as expected: {e}")

if __name__ == "__main__":
    doctest.testmod()  # Run the embedded tests to validate the implementation
    main()
