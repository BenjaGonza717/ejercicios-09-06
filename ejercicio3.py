estudiantes = []

menu = """*** MENÚ GENERAL ***

1. Agregar estudiante
2. Buscar estudiante
3. Eliminar estudiante
4. Mostrar estudiantes
5. Salir
"""

while True:

    try:

        print(menu)
        opc = int(input("Ingrese una opción: "))

        if opc == 1:

            agregar = input("Ingrese el nombre del estudiante: ")
            estudiantes.append(agregar)
            print("Estudiante agregado correctamente")

        elif opc == 2:

            buscar = input("Ingrese el nombre a buscar: ")

            if buscar in estudiantes:
                print("Estudiante encontrado")
            else:
                print("Estudiante no encontrado")

        elif opc == 3:

            eliminar = input("Ingrese el nombre a eliminar: ")

            if eliminar in estudiantes:
                estudiantes.remove(eliminar)
                print("Estudiante eliminado")
            else:
                print("Estudiante no existe")

        elif opc == 4:

            print("Lista de estudiantes:")

            for estudiante in estudiantes:
                print(estudiante)

        elif opc == 5:

            print("¡Gracias por usar el programa!")
            break

        else:

            print("Ingrese una opción válida")

    except:

        print("Ingrese una opción válida")