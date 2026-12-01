import numpy as np
key = np.array([[3, 3], [2, 5]])
text = input("Enter message: ").upper().replace(" ", "")
if len(text) % 2 != 0:
    text += "X"
encrypted = ""
for i in range(0, len(text), 2):
    pair = [ord(text[i])-65, ord(text[i+1])-65]
    result = np.dot(key, pair) % 26
    encrypted += chr(result[0]+65) + chr(result[1]+65)
print("Encrypted:", encrypted)
det = int(round(np.linalg.det(key))) % 26
inv_det = pow(det, -1, 26)
adj = np.array([[5, -3], [-2, 3]])
inverse_key = (inv_det * adj) % 26
decrypted = ""
for i in range(0, len(encrypted), 2):
    pair = [ord(encrypted[i])-65, ord(encrypted[i+1])-65]
    result = np.dot(inverse_key, pair) % 26
    decrypted += chr(int(result[0])+65) + chr(int(result[1])+65)
print("Decrypted:", decrypted)