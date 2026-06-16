laberinto = [
    ['F', 1,  1,  1,  0,  1,  1,  1,  1],
    [-2,  0,  0, -1,  0,  1,  0,  1,  0],
    [ 1,  1,  0,  1,  1,  1,  0,  1,  0],
    [ 0,  1,  0, -1,  0,  0,  0, -1,  0],
    [ 1,  1,  1,  1,  1,  1,  1,  1,  0],
    [-1,  0,  0,  0,  0,  0,  0,  0,  1],
    [ 1,  1,  1,  1, -1,  1,  0,  1,  0],
    [ 1,  0,  0,  1,  0,  1,  0,  1,  0],
    ['I', 1, -1,  1,  1,  1,  0,  1,  1],
]

FILAS = 9
COLS  = 9
VIDAS_INICIO = 3

def mostrar_laberinto(matriz, titulo=""):
    if titulo:
        print(titulo)
    for fila in matriz:
        print(" ".join(f"{str(c):>3}" for c in fila))
    print()

def valor_celda(celda):
    if celda == 'F' or celda == 'I':
        return 1
    return celda

def backtracking(laberinto, fila, col, vidas, visitado, camino, solucion):
    if fila < 0 or fila >= FILAS or col < 0 or col >= COLS:
        return False
    if visitado[fila][col]:
        return False
    celda = laberinto[fila][col]
    if celda == 0:
        return False

    costo = valor_celda(celda)
    nuevas_vidas = vidas + costo if costo < 0 else vidas

    if nuevas_vidas <= 0:
        return False

    visitado[fila][col] = True
    camino.append((fila, col))
    print(f"  Paso {len(camino):>2}: [{fila}][{col}] = {str(celda):>3}  | Vidas: {nuevas_vidas}")

    if fila == 0 and col == 0:
        solucion.extend(camino)
        return True

    for df, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        nueva_fila = fila + df
        nueva_col  = col + dc
        if backtracking(laberinto, nueva_fila, nueva_col, nuevas_vidas, visitado, camino, solucion):
            return True

    camino.pop()
    visitado[fila][col] = False
    return False

def marcar_camino(laberinto, solucion):
    resultado = [fila[:] for fila in laberinto]
    for i, (f, c) in enumerate(solucion):
        if resultado[f][c] != 'F' and resultado[f][c] != 'I':
            resultado[f][c] = '*'
    return resultado

mostrar_laberinto(laberinto, "=== LABERINTO ORIGINAL ===")

visitado  = [[False] * COLS for _ in range(FILAS)]
camino    = []
solucion  = []

print("=== AVANCE PASO A PASO ===")
encontrado = backtracking(laberinto, 8, 0, VIDAS_INICIO, visitado, camino, solucion)

print()
if encontrado:
    print("=== RATON SALIO DEL LABERINTO ===")
    resultado = marcar_camino(laberinto, solucion)
    mostrar_laberinto(resultado, "=== CAMINO SOLUCIÓN (marcado con *) ===")
    print(f"Pasos totales: {len(solucion)}")
else:
    print("=== EL RATON NO PUDO SALIR DEL LABERINTO ===")
    mostrar_laberinto(laberinto, "=== LABERINTO SIN SOLUCIÓN ===")