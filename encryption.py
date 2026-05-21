import string


# Function to prepare the key
# (remove duplicates, replace J with I, convert to uppercase)
def prepare_key(key):
    result = ""
    seen = [False] * 26

    for c in key:
        c = c.upper()

        if c == 'J':
            c = 'I'

        if c.isalpha() and not seen[ord(c) - ord('A')]:
            result += c
            seen[ord(c) - ord('A')] = True

    # Add remaining letters (skip J)
    for c in string.ascii_uppercase:
        if c == 'J':
            continue

        if not seen[ord(c) - ord('A')]:
            result += c

    return result


# Create 5x5 matrix
def create_matrix(key):
    matrix = []
    k = 0

    for i in range(5):
        row = []

        for j in range(5):
            row.append(key[k])
            k += 1

        matrix.append(row)

    return matrix


# Find character position in matrix
def find_position(matrix, c):
    if c == 'J':
        c = 'I'

    for i in range(5):
        for j in range(5):
            if matrix[i][j] == c:
                return i, j

    return -1, -1


# Prepare plaintext
def prepare_text(text):

    # Remove spaces/symbols and convert to uppercase
    filtered = ""

    for c in text:
        if c.isalpha():
            c = c.upper()

            if c == 'J':
                c = 'I'

            filtered += c

    result = ""
    i = 0

    while i < len(filtered):

        first = filtered[i]

        # Last character
        if i + 1 >= len(filtered):
            result += first + 'X'
            i += 1

        else:
            second = filtered[i + 1]

            # Same letters → insert X
            if first == second:
                result += first + 'X'
                i += 1

            else:
                result += first + second
                i += 2

    return result


# Encryption function
def playfair_encrypt(plaintext, matrix):

    prepared = prepare_text(plaintext)

    ciphertext = ""

    for i in range(0, len(prepared), 2):

        a = prepared[i]
        b = prepared[i + 1]

        row1, col1 = find_position(matrix, a)
        row2, col2 = find_position(matrix, b)

        # Same row
        if row1 == row2:

            ciphertext += matrix[row1][(col1 + 1) % 5]
            ciphertext += matrix[row2][(col2 + 1) % 5]

        # Same column
        elif col1 == col2:

            ciphertext += matrix[(row1 + 1) % 5][col1]
            ciphertext += matrix[(row2 + 1) % 5][col2]

        # Rectangle rule
        else:

            ciphertext += matrix[row1][col2]
            ciphertext += matrix[row2][col1]

    return ciphertext


# Decryption function
def playfair_decrypt(ciphertext, matrix):

    plaintext = ""

    for i in range(0, len(ciphertext), 2):

        a = ciphertext[i]
        b = ciphertext[i + 1]

        row1, col1 = find_position(matrix, a)
        row2, col2 = find_position(matrix, b)

        # Same row
        if row1 == row2:

            plaintext += matrix[row1][(col1 - 1) % 5]
            plaintext += matrix[row2][(col2 - 1) % 5]

        # Same column
        elif col1 == col2:

            plaintext += matrix[(row1 - 1) % 5][col1]
            plaintext += matrix[(row2 - 1) % 5][col2]

        # Rectangle rule
        else:

            plaintext += matrix[row1][col2]
            plaintext += matrix[row2][col1]

    # Remove trailing X if added as padding
    if plaintext.endswith('X'):
        plaintext = plaintext[:-1]

    return plaintext


# Display matrix with I/J together
def display_matrix(matrix):

    print("\n5×5 Key Matrix:")

    for row in matrix:

        display_row = []

        for ch in row:

            if ch == 'I':
                display_row.append("I/J")
            else:
                display_row.append(ch)

        print(" ".join(display_row))


# Main program
def main():

    print("Playfair Cipher (I and J treated as same)\n")

    key = input("Enter key: ")
    text = input("Enter message: ")

    prepared_key = prepare_key(key)

    matrix = create_matrix(prepared_key)

    # Show matrix
    display_matrix(matrix)

    # Encrypt
    encrypted = playfair_encrypt(text, matrix)

    # Decrypt
    decrypted = playfair_decrypt(encrypted, matrix)

    print("\nPrepared Text :", prepare_text(text))
    print("Encrypted     :", encrypted)
    print("Decrypted     :", decrypted)


# Run program
if __name__ == "__main__":
    main()