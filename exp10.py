import hashlib

text = input("Enter the text: ")

md5 = hashlib.md5()
md5.update(text.encode())

digest = md5.hexdigest()

print("MD5 Message Digest:", digest)