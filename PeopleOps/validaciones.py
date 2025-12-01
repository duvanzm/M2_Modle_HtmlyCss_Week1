# Colorama 
from colorama import init, Fore, Back, Style
# importo modulo de datetime
from datetime import datetime, date, time, timedelta

# Validaciones de entrada

# Valores esteros
def datoInt(msg):
    
    try:
        datoInt = int(input(msg))
        if datoInt <= 0:
            print( print(Fore.RED + "El dato debe ser un numero positivo"))
        return datoInt
    except:
        print(Fore.YELLOW + "El dato debe ser un numero entero")

#Valores Tipe fecha

def fecha(msg):
    try:
        entrada = input(msg)
        if entrada:
            fecha = datetime.strftime(entrada, "%Y-%m-%d" ).date()
            return fecha
        else:
            print(Fore.RED + "Este campo no pude estar vacio")
    except:
        print(Fore.RED + "Fecha inválida, intente de nuevo")