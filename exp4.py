import string
alphabet = string.ascii_uppercase
key = input("Enter 26-letter substitution key: ").upper()
text = input("Enter the message: ").upper()

if len(key) != 26 or len(set(key)) != 26 or not key.isalpha():
    print("Invalid key! Enter 26 unique letters.")

else:
    encrypted = ""

    for ch in text:
        if ch in alphabet:
            encrypted += key[alphabet.index(ch)]
        else:
            encrypted += ch

    print("Encrypted message:", encrypted)

    decrypted = ""

    for ch in encrypted:
        if ch in key:
            decrypted += alphabet[key.index(ch)]
        else:
            decrypted += ch

    print("Decrypted message:", decrypted)