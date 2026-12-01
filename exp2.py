text = "Hello World"

print("Original String:", text)

print("\nAfter AND operation with 127:")
for ch in text:
    result = ord(ch) & 127
    print(chr(result), end="")

print("\n\nAfter XOR operation with 127:")
for ch in text:
    result = ord(ch) ^ 127
    print(result, end=" ")

print()