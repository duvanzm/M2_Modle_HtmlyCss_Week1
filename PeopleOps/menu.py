from empleados_serv import *
from validaciones import *

# Gestion de empleados

def menu_empleados():

    while True:
        print(Fore.BLUE + "\n---Gestion de Empleados---\n")
        print("1. Registrar empleados\n" \
        "2. Listar empleados\n" \
        "3. Consultar un empleado\n" \
        "4. Atras\n")

        opcion = datoInt("Elija una opcion: ")

        if opcion == 1:
            print(Fore.BLUE + "\n---Registrando Empleados---")
            data = [{
                "id": input("Id / Cedula: ").lower(), 
                "full_name": input("Nombre Completo: ").lower(), 
                "cargo": input("Cargo: ").lower(), 
                "area": input("Area: ").lower(), 
                "start_date": input("Fecha Inicio de Contrato: ").lower()
            }]
            register_employees(data)

        elif opcion == 2:
            print(Fore.BLUE + "\n---Listando Empleados---")
            list_employees()

        elif opcion == 3:
            print(Fore.BLUE + "\n---Consultando Empleado---")
            id = input("Ingrese un Id / Cedula: ")
            consultar_empleado(id)
        elif opcion == 4:
            break
        else:
            print(Fore.RED + "Opcion Invalidad")
            print(Fore.YELLOW + "Vuelve a Intentarlo")

        