from Crypto.Cipher import DES

key = input("Enter 8-character key: ").encode()
text = input("Enter 8-character message: ").encode()

if len(key) != 8 or len(text) != 8:
    print("Key and message must be exactly 8 characters.")
else:
    cipher = DES.new(key, DES.MODE_ECB)
    encrypted = cipher.encrypt(text)

    print("Encrypted message:", encrypted.hex())

    decipher = DES.new(key, DES.MODE_ECB)
    decrypted = decipher.decrypt(encrypted)

    print("Decrypted message:", decrypted.decode())