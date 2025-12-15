import numpy as np
def normalizar(lista, modo):
    arr = np.array(lista, dtype=float)
    if modo not in ["minmax", "zscore", "unit"]:
        print("Error: Modo no válido")
        return lista
    if modo == "minmax":
        min_val = arr.min()
        max_val = arr.max()
        rango = max_val - min_val
        if rango == 0:
            return np.zeros_like(arr).tolist()       
        resultado = (arr - min_val) / rango
    elif modo == "zscore":
        std_val = arr.std()
        mean_val = arr.mean()
        if std_val == 0:
            return np.zeros_like(arr).tolist()   
        resultado = (arr - mean_val) / std_val
    elif modo == "unit":
        norma = np.linalg.norm(arr)
        if norma == 0:
            return np.zeros_like(arr).tolist()
        resultado = arr / norma
    return resultado.tolist()
if __name__ == "__main__":
    valores = [10, 20, 30]
    print(f"Original: {valores}")
    print("MinMax:", normalizar(valores, "minmax"))
    print("Z-Score:", normalizar(valores, "zscore"))
    print("Unit:  ", normalizar(valores, "unit"))