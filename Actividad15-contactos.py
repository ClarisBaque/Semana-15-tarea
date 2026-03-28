# Programa de gestión de contactos
# Uso de diccionarios en Python

def mostrar_menu():
    print("\n--- MENÚ ---")
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")

def agregar(contactos):
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    
    if nombre in contactos:
        print("Ese contacto ya existe.")
    else:
        contactos[nombre] = telefono
        print("Contacto guardado.")

def mostrar(contactos):
    if not contactos:
        print("No hay contactos.")
    else:
        print("\nContactos guardados:")
        for nombre, telefono in contactos.items():
            print(f"{nombre} -> {telefono}")

def buscar(contactos):
    nombre = input("Ingrese el nombre a buscar: ")
    
    if nombre in contactos:
        print(f"Teléfono de {nombre}: {contactos[nombre]}")
    else:
        print("No se encontró el contacto.")

def eliminar(contactos):
    nombre = input("Ingrese el nombre a eliminar: ")
    
    if nombre in contactos:
        contactos.pop(nombre)
        print("Contacto eliminado.")
    else:
        print("Ese contacto no existe.")

# Programa principal
def main():
    contactos = {}  # diccionario vacío

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar(contactos)
        elif opcion == "2":
            mostrar(contactos)
        elif opcion == "3":
            buscar(contactos)
        elif opcion == "4":
            eliminar(contactos)
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida.")

# Ejecutar programa
if __name__ == "__main__":
    main()