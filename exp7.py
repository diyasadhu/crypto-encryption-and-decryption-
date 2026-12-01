p = int(input("Enter prime number p: "))
q = int(input("Enter prime number q: "))
n = p * q
phi = (p - 1) * (q - 1)
e = int(input("Enter public key e: "))
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
if gcd(e, phi) != 1:
    print("Invalid key!")
else:
    d = pow(e, -1, phi)
    print("Public Key:", (e, n))
    print("Private Key:", (d, n))
    msg = int(input("Enter message: "))
    cipher = pow(msg, e, n)
    print("Encrypted message:", cipher)
    decrypted = pow(cipher, d, n)
    print("Decrypted message:", decrypted)