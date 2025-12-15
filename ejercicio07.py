estudiantes = []
def agregar_estudiante():
    print("\n--- Agregar Estudiante ---")
    nombre = input("Nombre: ")
    try:
        edad = int(input("Edad: "))
        promedio = float(input("Promedio: "))
        
        estudiante = {
            "nombre": nombre,
            "edad": edad,
            "promedio": promedio
        }
        estudiantes.append(estudiante)
        print("Estudiante registrado con éxito.")
    except ValueError:
        print("Error: Edad o promedio inválidos.")

def mostrar_estudiantes():
    print("\n--- Lista de Estudiantes ---")
    if not estudiantes:
        print("No hay estudiantes registrados.")
    else:
        for i, est in enumerate(estudiantes, 1):
            print(f"{i}. Nombre: {est['nombre']}, Edad: {est['edad']}, Promedio: {est['promedio']}")

def mostrar_mejor_promedio():
    print("\n--- Mejor Estudiante ---")
    if not estudiantes:
        print("No hay datos.")
    else:
        mejor = max(estudiantes, key=lambda x: x['promedio'])
        print(f"El mejor promedio es {mejor['promedio']} de {mejor['nombre']}")

def buscar_por_nombre():
    print("\n--- Buscar Estudiante ---")
    nombre_busqueda = input("Ingrese el nombre a buscar: ").lower()
    encontrados = [e for e in estudiantes if nombre_busqueda in e['nombre'].lower()]
    
    if encontrados:
        for est in encontrados:
            print(f"Encontrado: {est}")
    else:
        print("No se encontraron coincidencias.")

def eliminar_por_nombre():
    print("\n--- Eliminar Estudiante ---")
    nombre_eliminar = input("Ingrese el nombre exacto a eliminar: ")
    global estudiantes
    nueva_lista = [e for e in estudiantes if e['nombre'] != nombre_eliminar]
    
    if len(nueva_lista) < len(estudiantes):
        estudiantes = nueva_lista
        print(f"Estudiante '{nombre_eliminar}' eliminado.")
    else:
        print("No se encontró ese nombre.")

def menu():
    while True:
        print("\n=== SISTEMA DE ESTUDIANTES ===")
        print("1. Agregar estudiante")
        print("2. Mostrar estudiantes")
        print("3. Mostrar estudiante con mejor promedio")
        print("4. Buscar por nombre")
        print("5. Eliminar por nombre")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            agregar_estudiante()
        elif opcion == '2':
            mostrar_estudiantes()
        elif opcion == '3':
            mostrar_mejor_promedio()
        elif opcion == '4':
            buscar_por_nombre()
        elif opcion == '5':
            eliminar_por_nombre()
        elif opcion == '6':
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()