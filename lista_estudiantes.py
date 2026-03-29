# Crear la lista vacia
estudiantes = []

#Funcion para agregar estudiantes
def agregar_estudiante ():
    nombre = input("Ingrese el nombre del estudiante: ")
    estudiantes.append(nombre)
    print("Estudiante agregado correctamente.\n")

#Funcion para mostar estudiantes
def mostrar_estudiantes():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.\n")
    else:
        print("Lista de estudiantes:")
        for i, estudiante in enumerate(estudiantes, start=1):
            print(f"{i}.¨{estudiante}")
        print()

#Funcion para eliminar estudiante
def eliminar_estudiante():
    nombre = input("Ingrese el nombre del estudiante a eliminar: ")
    if nombre in estudiantes:
        estudiantes.remove(nombre)
        print("Estudiante eliminado.\n")
    else:
        print("Estudiante no encontrado.\n")

# Menu principal
while True:
    print("=== MENU ===")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Eliminar estudiante")
    print("4.Salir")
    
    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        agregar_estudiante()
    elif opcion == "2":
        mostrar_estudiantes()
    elif opcion == "3":
        eliminar_estudiante()
    elif opcion == "4":
        print("Programa finalizado.")
        break
    else:
        print("Opcion invalida.\n")