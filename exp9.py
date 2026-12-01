import hashlib

text = input("Enter the text: ")

sha1 = hashlib.sha1()
sha1.update(text.encode())

digest = sha1.hexdigest()

print("SHA-1 Message Digest:", digest)