print("--- Calculadora de Salario ---")
try:
    salario_base = float(input("Ingrese Salario Base: "))
    horas_extras = float(input("Ingrese horas extras trabajadas: "))
    pago_hora_extra = float(input("Ingrese pago por hora extra: "))
    bono = float(input("Ingrese monto de bonificaciones: "))
    afp = float(input("Ingrese porcentaje de AFP (ej. 10): "))
    salud = float(input("Ingrese porcentaje de Salud (ej. 5): "))

    ingreso_extras = horas_extras * pago_hora_extra
    salario_bruto = salario_base + ingreso_extras + bono
    
    desc_afp = salario_base * (afp / 100)
    desc_salud = salario_base * (salud / 100)
    total_descuentos = desc_afp + desc_salud
    
    salario_neto = salario_bruto - total_descuentos

    print("\n--- Resultados ---")
    print(f"Salario Bruto: {salario_bruto:.2f}")
    print(f"Descuentos Totales: {total_descuentos:.2f}")
    print(f"Salario Neto: {salario_neto:.2f}")

except ValueError:
    print("Error: Ingrese solo números.")