# Playfair Cipher Implementation

This is a Python implementation of the **Playfair Cipher**, a classic symmetric encryption technique that encrypts pairs of letters (digraphs) instead of single letters. 

This script was created for an Information Security lab and demonstrates the core rules of the Playfair algorithm.

## Features
- **Key Matrix Generation**: Automatically generates a 5x5 grid based on the provided key. Duplicate letters in the key are ignored.
- **`I` and `J` Handling**: Treats `J` as `I` to fit the 26-letter standard English alphabet into the 25-cell (5x5) matrix.
- **Message Preparation**: 
  - Removes spaces and non-alphabetical characters.
  - Inserts the filler letter `X` between identical consecutive letters.
  - Appends an `X` at the end if the number of letters is odd.
- **Encryption & Decryption**: Full support for both encrypting a plaintext message and decrypting a ciphertext using the 3 Playfair rules (Same Row, Same Column, Rectangle).

## Prerequisites
- **Python 3.x**

## Usage
Run the script using Python from your terminal or command prompt:

```bash
python encryption.py
```

The program will prompt you to enter a key and a message you wish to encrypt.

### Example

```text
Playfair Cipher (I and J treated as same)

Enter key: secure
Enter message: hello world

5×5 Key Matrix:
S E C U R
A B D F G
H I/J K L M
N O P Q T
V W X Y Z

Prepared Text : HELXLOWORLDX
Encrypted     : IGMXQMTMVMOZ
Decrypted     : HELXLOWORLD
```

## How It Works 
1. **Prepare the Key**: Removes spaces and duplicates from the user-provided key, appends the rest of the alphabet, and generates the 5x5 matrix.
2. **Prepare the Text**: Cleans up the plaintext and splits it into pairs.
3. **The Playfair Rules**:
   - **Same Row:** Each letter is replaced by the letter to its immediate right.
   - **Same Column:** Each letter is replaced by the letter immediately below it.
   - **Rectangle:** Each letter is replaced by the letter in the same row but in the column of the other letter.
4. **Decryption**: Works in reverse, shifting left and up instead of right and down.
