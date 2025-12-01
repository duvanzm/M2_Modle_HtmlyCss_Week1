from colorama import init, Fore, Back, Style
import csv
import os
from vacaciones import *
from empleados_serv import consultar_empleado
from datetime import datetime, date, time, timedelta
# Gestion de Vacaciones

# Fechas y manejo 
# https://chatgpt.com/c/69279b76-2074-8333-983b-945d86910c32

filename = "data_csv/vacaciones.csv"
def register_request(id):
    empleado = consultar_empleado(id)
    dias =  (date.today() - empleado["start_date"]).days
    month = dias // 30
   
    if month >= 6:
        
       name = input("Ingrese Nombre: ")
       start_date =4
       and_date = 4
       print(f"Días disponibles {id}")
       dias = 5
       
       data_request = [
            {
            "id": id,
            "name": name,
            "start_date": start_date,
            "and_date": and_date,
            "dias": 4,
            "status": "PENDIENTE",
            "mouth": 4,
            "year": 4
            }
            ]
    else:
       print(Fore.RED + "\nDebe tener mas de 6 meses laborados\n")
    



    
    exit_filename = os.path.isfile(filename)

    with open(filename, "a", newline="", encoding="uft-8") as f:
        fieldnames = ["id", "name", "star_date", "end_date", "days", "status", "month", "year"]

        writer = csv.DictWriter(f,fieldnames=fieldnames)

        if not exit_filename or os.path.getsize(filename) == 0:
            writer.writeheader()

        writer.writerows(data_request)
        print(Fore.GREEN + "\nSe registro la solicitud\n")


def min_time_request_holidays(mgs):
    star_work = input("Ingrese la fecha en que inicio su contracto \n(dia/mes/año): ")