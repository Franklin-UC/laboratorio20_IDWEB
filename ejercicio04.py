print("--- Calculadora de Impuestos ---")
try:
    mensual = float(input("Ingrese ingreso mensual: "))
    anual = mensual * 14 
    
    impuesto = 0.0
    pendiente = anual
    
    print(f"\nIngreso Anual: {anual:.2f}")
    print("--- Detalle ---")

    base_t1 = 20000
    monto_t1 = min(pendiente, base_t1)
    print(f"Tramo [0-20000]: {0.00} (0%)")
    pendiente -= monto_t1

    if pendiente > 0:
        base_t2 = 30000 
        monto_t2 = min(pendiente, base_t2)
        imp_t2 = monto_t2 * 0.10
        impuesto += imp_t2
        print(f"Tramo <20000-50000]: {imp_t2:.2f} (10%)")
        pendiente -= monto_t2

    if pendiente > 0:
        base_t3 = 50000 
        monto_t3 = min(pendiente, base_t3)
        imp_t3 = monto_t3 * 0.20
        impuesto += imp_t3
        print(f"Tramo <50000-100000]: {imp_t3:.2f} (20%)")
        pendiente -= monto_t3
        
    if pendiente > 0:
        imp_t4 = pendiente * 0.30
        impuesto += imp_t4
        print(f"Tramo >100000: {imp_t4:.2f} (30%)")
        
    tasa = (impuesto / anual * 100) if anual > 0 else 0
    
    print("-" * 20)
    print(f"Total Impuestos: {impuesto:.2f}")
    print(f"Tasa efectiva: {tasa:.2f}%")

except ValueError:
    print("Error: Dato no válido.")