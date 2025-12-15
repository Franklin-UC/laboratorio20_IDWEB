n = 0
while n < 3:
    try:
        n = int(input("Ingrese N (>= 3): "))
        if n < 3:
            print("Debe ser mayor o igual a 3.")
    except ValueError:
        print("Debe ser un entero.")

matriz = [[0] * n for _ in range(n)]
x, y = 0, 0
dx, dy = 1, 0

for i in range(1, n*n + 1):
    matriz[y][x] = i
    nx, ny = x + dx, y + dy
    
    if 0 <= nx < n and 0 <= ny < n and matriz[ny][nx] == 0:
        x, y = nx, ny
    else:
        dx, dy = -dy, dx 
        x, y = x + dx, y + dy

print(f"\nMatriz {n}x{n}:")
ancho = len(str(n*n)) + 1
for fila in matriz:
    for num in fila:
        print(f"{num:>{ancho}}", end=" ")
    print()