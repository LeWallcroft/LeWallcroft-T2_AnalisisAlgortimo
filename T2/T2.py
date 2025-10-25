import random

def generar_palabra(longitud=4):
    #Genera palabra aleatoria de la longitud especificada
    return ''.join(chr(random.randint(97, 122)) for _ in range(longitud))

def crear_matriz(n):
    #crea una matriz cuadrada n x n con palabras aleatorias de 4 letras
    return [[generar_palabra() for _ in range(n)] for _ in range(n)]

def imprimir_matriz(matriz):
    #imprime la matriz en forma de cuadrado
    for fila in matriz:
        print(" ".join(fila))
    print()

def tiene_vocal(palabra):
    #verifica si una palabra contiene al menos una vocal
    vocales = {'a', 'e', 'i', 'o', 'u'}
    return any(letra in vocales for letra in palabra)

def contar_vocales_dyv(matriz, fila_inicio=0, col_inicio=0, tamaño=None):
    
    #contando palabtras cpon Divide y Vencerás
    #divide la matriz recursivamente hasta elementos individuales
    
    if tamaño is None:
        tamaño = len(matriz)
    
    # elemento individual 1x1
    if tamaño == 1:
        palabra = matriz[fila_inicio][col_inicio]
        return 1 if tiene_vocal(palabra) else 0
    
    # dividir en 4 submatrices
    mitad = tamaño // 2
    
    # llamadas recursivas para las 4 submatrices
    resultado = 0
    resultado += contar_vocales_dyv(matriz, fila_inicio, col_inicio, mitad)
    resultado += contar_vocales_dyv(matriz, fila_inicio, col_inicio + mitad, tamaño - mitad)
    resultado += contar_vocales_dyv(matriz, fila_inicio + mitad, col_inicio, tamaño - mitad)
    resultado += contar_vocales_dyv(matriz, fila_inicio + mitad, col_inicio + mitad, tamaño - mitad)
    
    return resultado

def main():
    
    try:
        n = int(input("Ingrese el tamaño de la matriz cuadrada (n x n): "))
        if n <= 0:
            print("El tamaño debe ser un número positivo.")
            return
    except ValueError:
        print("Por favor, ingrese un número válido.")
        return
    
    # Crear matriz
    matriz = crear_matriz(n)
    
    # Mostrar matriz
    print(f"\nMatriz {n}x{n} generada:")
    imprimir_matriz(matriz)
    
    # Contar palabras con vocales usando Divide y Vencerás
    palabras_con_vocales = contar_vocales_dyv(matriz)
    
    # Mostrar resultado
    print(f"Cantidad de palabras que contienen al menos una vocal: {palabras_con_vocales}")

if __name__ == "__main__":
    main()