from collections import deque

# tamaño de la matriz
filas = int(input("ingrese la cantidad de filas: "))
columnas = int(input("ingrese la cantidad de columnas: "))

if filas <= 0 or columnas <= 0:
    print("las filas y columnas deben ser mayores que 0")
    exit()

# crear matriz
matriz = [[0 for _ in range(columnas)] for _ in range(filas)]

# validar posiciones
def valido(f, c):
    return 0 <= f < filas and 0 <= c < columnas

# imprimir con símbolos
def imprimir_simbolos(m):
    for fila in m:
        for celda in fila:
            if celda == 0:
                print("*", end=" ")
            elif celda == 1:
                print("#", end=" ")
            elif celda == 2:
                print("E", end=" ")
            elif celda == 3:
                print("S", end=" ")
            elif celda == 5:
                print(".", end=" ")
        print()

# poner entrada
def poner_entrada(m):
    f = int(input("fila de entrada: "))
    c = int(input("columna de entrada: "))
    if valido(f, c):
        m[f][c] = 2
        return f, c
    else:
        print("posición inválida")
        return None, None

# poner salida
def poner_salida(m):
    f = int(input("fila de salida: "))
    c = int(input("columna de salida: "))
    if valido(f, c):
        m[f][c] = 3
        return f, c
    else:
        print("posición inválida")
        return None, None

# poner paredes
def poner_paredes(m):
    n = int(input("¿cuántas paredes desea colocar?: "))
    for _ in range(n):
        f = int(input("fila pared: "))
        c = int(input("columna pared: "))
        if valido(f, c) and m[f][c] == 0:
            m[f][c] = 1

# BFS
def bfs(m, inicio_f, inicio_c):
    visitado = [[False]*columnas for _ in range(filas)]
    padre = {}
    cola = deque()

    cola.append((inicio_f, inicio_c))
    visitado[inicio_f][inicio_c] = True

    while cola:
        f, c = cola.popleft()

        if m[f][c] == 3:  # salida
            camino = []
            while (f, c) != (inicio_f, inicio_c):
                camino.append((f, c))
                f, c = padre[(f, c)]
            camino.append((inicio_f, inicio_c))
            camino.reverse()
            return camino

        for df, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nf, nc = f + df, c + dc
            if valido(nf, nc) and not visitado[nf][nc] and m[nf][nc] != 1:
                visitado[nf][nc] = True
                padre[(nf, nc)] = (f, c)
                cola.append((nf, nc))

    return None

# =========================
# PROGRAMA PRINCIPAL
# =========================

entrada_f, entrada_c = poner_entrada(matriz)
salida_f, salida_c = poner_salida(matriz)
poner_paredes(matriz)

camino = bfs(matriz, entrada_f, entrada_c)

if camino:
    for f, c in camino:
        if matriz[f][c] == 0:
            matriz[f][c] = 5
else:
    print("no hay camino")

imprimir_simbolos(matriz)
