from colorama import init, Fore, Back, Style
from login import *
from menu import *
from vacaciones import *
# Menu principal




def app():
    # Menu Principal 
    while True:

        init(autoreset=True) 

        print(Fore.BLUE + "\n App PeopleOps\n") 

        print("1. Iniciar Sesion")
        print("2. Registrarse\n")
        op = datoInt("Elija una opcion: ")
        
        if op == 1:
            # Login
            print(Fore.BLUE + "\n---Iniciando Sesion---\n")            
            user = input("Ingrese Usuario: ").lower()
            password = input("Ingrese Password: ").lower()
            user_login = login(user, password)
            # Valido el login para dar inicio al menu de usuarios
            if user_login:
                while True:
                    # Menu Principal
                    print(Fore.BLUE + "\n---Menu Principal---")
                    print("\n1. Gestion de Empleados\n" \
                    "2. Gestion de Solicitud Vacaciones\n" \
                    "3. Cerrar Sesion\n")
                    # datoInt Funcio validadora
                    opcion = datoInt("Elija una opcion (1, 2): ")

                    if opcion == 1:
                        # Menu de gestion de empleados
                        menu_empleados()
                    elif opcion == 2:
                        # Menu de gestion de Solicituddes
                        # request()
                        print("")
                    elif opcion == 3:
                        # Cerrar sesion
                        print(Fore.YELLOW + "\nSesion Cerrada")
                        break
                        # opcion invalidad
                    else:
                        print(Fore.RED + "Opcion Invalidad")
                        print(Fore.YELLOW + "Vuelve a Intentarlo")

            else:
                print(Fore.RED + "\nUsuario o password Incorectos")
                print(Fore.YELLOW + "Intenta Nuevamente\n")
                print(user_login)

        elif op == 2:
            # Registro de usuario
            print(Fore.BLUE + "\n---Registrando Usuario---\n")
            user = input("Ingrese Usuario: ").lower()
            password = input("Ingrese Password: ").lower()
            rol= input("Ingrese su rol: ").lower()
            # regitrar y guardar new user en el csv
            register_users(user, password, rol)

     
        
# valida que solo se pueda correr o ejecutar el archivo app() desde app
if __name__ == "__main__":
    app()