def bin8(n):
    return format(n & 0xFF, '08b')
def rotar_izquierda(n, bits):
    return ((n << bits) | (n >> (8 - bits))) & 0xFF
def rotar_derecha(n, bits):
    return ((n >> bits) | (n << (8 - bits))) & 0xFF

n = 0b10110011

print("Original:", bin8(n))

print("Rotación izquierda 1:", bin8(rotar_izquierda(n,1)))
print("Rotación izquierda 2:", bin8(rotar_izquierda(n,2)))

print("Rotación derecha 1:", bin8(rotar_derecha(n,1)))