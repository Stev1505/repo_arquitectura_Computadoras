def bin8(n):
    # Convierte un número a binario de 8 bits
    return format(n & 0xFF, '08b')

def desplazar_izquierda(n, bits):
    # Desplazamiento lógico a la izquierda (mete ceros)
    return (n << bits) & 0xFF

def desplazar_derecha(n, bits):
    # Desplazamiento lógico a la derecha (mete ceros)
    return (n >> bits) & 0xFF

def rotar_izquierda(n, bits):
    # Rotación a la izquierda (los bits que salen regresan por la derecha)
    return ((n << bits) | (n >> (8 - bits))) & 0xFF

def rotar_derecha(n, bits):
    # Rotación a la derecha (los bits que salen regresan por la izquierda)
    return ((n >> bits) | (n << (8 - bits))) & 0xFF


# Número del alumno
n = int("01101001", 2)

print("Número original:           ", bin8(n))
print("Desplazamiento << 3:       ", bin8(desplazar_izquierda(n, 3)))
print("Desplazamiento >> 2:       ", bin8(desplazar_derecha(n, 2)))
print("Rotación izquierda 2:      ", bin8(rotar_izquierda(n, 2)))
print("Rotación derecha 3:        ", bin8(rotar_derecha(n, 3)))
