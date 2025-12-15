import math
def normalizar(lista, modo):

    if not lista:
        return []
    modos_validos = ["minmax", "zscore", "unit"]
    if modo not in modos_validos:
        print(f"Error: Modo '{modo}' no reconocido. Use: {modos_validos}")
        return lista
    
    nueva_lista = []
    if modo == "minmax":
        min_val = min(lista)
        max_val = max(lista)
        rango = max_val - min_val
        
        if rango == 0: 
            return [0.0] * len(lista)
            
        nueva_lista = [(x - min_val) / rango for x in lista]
    elif modo == "zscore":
        n = len(lista)
        media = sum(lista) / n
        
        suma_cuadrados = sum((x - media) ** 2 for x in lista)
        desviacion = math.sqrt(suma_cuadrados / n)
        
        if desviacion == 0: 
            return [0.0] * len(lista)
            
        nueva_lista = [(x - media) / desviacion for x in lista]
    elif modo == "unit":

        suma_cuadrados_vector = sum(x ** 2 for x in lista)
        norma = math.sqrt(suma_cuadrados_vector)
        
        if norma == 0: 
            return [0.0] * len(lista)
            
        nueva_lista = [x / norma for x in lista]
    return nueva_lista
if __name__ == "__main__":
    valores = [10, 20, 30]
    print(f"Original: {valores}")
    
    resultado_minmax = normalizar(valores, "minmax")
    print(f"MinMax: {resultado_minmax}")
    
    resultado_zscore = normalizar(valores, "zscore")
    print(f"Z-Score: {resultado_zscore}")
    
    resultado_unit = normalizar(valores, "unit")
    print(f"Unit:   {resultado_unit}")