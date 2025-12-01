from colorama import init, Fore, Back, Style
import csv
import os
# Servicios Gention de Empleados

filename = "data_csv/empleados.csv"
def register_employees(data_employee):
    
    fieldnames = ["id", "full_name", "cargo", "area", "start_date"]

    # Saber si el archivo ya existe para no volver a escribir el header
    file_exists = os.path.isfile(filename)

    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        # Si el archivo NO existe o esta vacio → escribir encabezado
        if not file_exists or os.path.getsize(filename) == 0:
            writer.writeheader()

        # Escribir las nuevas filas
        writer.writerows(data_employee)

    print(Fore.GREEN + "\nempleado agregados correctamente\n") 

def list_employees():

    with open(filename, "r", newline="", encoding="utf-8" ) as f:
        reader = csv.DictReader(f)
        employees = list(reader)
        if not employees:
            print(Fore.YELLOW + "\nNo hay empleados registrados\n")
        for e in employees:
            print("\nEMPLEADOs:")
            print(f"\nNombre: {e["full_name"]}")
            print(f"Id: {e["id"]}")
            # print(f"Cargo: {e["cargo"]}")
            # print(f"Area: {e["area"]}")
            # print(f"Inicio de Contracto: {e["star_date"]}")

def consultar_empleado(id):
    
    with open(filename, "r", newline="", encoding="utf-8" ) as f:
        reader = csv.DictReader(f)
        employees = list(reader)
        e = next((e for e in employees if e["id"] == id), None)
        if e:
            # print(e)
            print("\nEMPLEADO:")
            print(f"\nNombre: {e["full_name"]}")
            print(f"Id: {e["id"]}")
            print(f"Cargo: {e["cargo"]}")
            print(f"Area: {e["area"]}")
            print(f"Inicio de Contracto: {e["start_date"]}")
        else:
            print(Fore.YELLOW + "\nEl empleado no esta registrado\n")    
            # print(e)