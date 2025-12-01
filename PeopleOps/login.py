from colorama import init, Fore, Back, Style
import csv
import os

# Gestion de usaurio

# Login

def login(user, password):
    
    with open("data_csv/usuarios.csv", "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        users = list(reader)
        for e in users:
            if e["user"] == user and e["password"] == password:
                
                return True    
    
    return False

def register_users(user, password, rol):
    filename = "data_csv/usuarios.csv"
    # Valida que el archivo exista True o False
    file_exists = os.path.isfile(filename)

    
    with open(filename, "r", newline="", encoding="utf-8") as fu :
        # Lee o traigo el csv en dict
        reader = csv.DictReader(fu)
        # Meto los dict en una list para crear una list de Dict
        users = list(reader)
        # Busco un en la data si esta el nuevo usuario 
        are_user = next((u for u in users if u["user"] == user),None)

        if not are_user:

            with open(filename, "a", newline="", encoding="utf-8") as f:
                fieldnames = ["user", "password", "rol"]

                writer = csv.DictWriter(f, fieldnames=fieldnames)
                                        # Valida que el archivo tenga datos en bytes dentro
                if not file_exists or os.path.getsize(filename) <= 0:
                    writer.writeheader()

                writer.writerows([{
                    "user": user,
                    "password": password,
                    "rol": rol
                }])

                # return True
                print(Fore.GREEN + "\nNuevo usuario Resistrado con Exito")
        else:
            # return False
            print(Fore.RED + "\nEse usuraio ya esta rigistrado")
            print(Fore.YELLOW + "Intente con un usuario diferente\n")
            print(are_user, users)
    

