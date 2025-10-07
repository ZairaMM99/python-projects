import random
print("Bienvenido a piedra papel o Tijera")
opcion_usuario = int(input("Coloca 0 para piedra, 1 para papel y 2 para tijeras\n"))

# Roca
piedra = ( """
    _______
---' ____)
      (_____)
      (_____)
      (____)
---.__(___)
""" )

# Papel
papel = ( """
     _______
---' ____)____
           ______)
          _______)
         _______)
---.__________)
""" )

# Tijeras
tijeras = ( """
    _______
---' ____)____
          ______)
       __________)
      (____)
---.__(___)
""" )

opciones = [piedra,papel,tijeras]
nombre_eleccion = ["Piedra","Papel","Tijeras"]

#Valida la opción valida 
if opcion_usuario >= 0 and opcion_usuario <= 2:
    #Calcular la opcion de la computadora
    opcion_computer = random.randint(0,2)

    #imprimir elecciones
    print(f"Tu elección fue: \n{nombre_eleccion[opcion_usuario]}")
    print(f"{opciones[opcion_usuario]}")

    print(f"La opción de la computadora fue: \n{nombre_eleccion[opcion_computer]}")
    print(f"{opciones[opcion_computer]}")

    #Validar el ganador
    if opcion_usuario == opcion_computer:
        print("Esto es un empate")
    elif (opcion_usuario == 0 and opcion_computer == 2) or \
        (opcion_usuario  == 1 and opcion_computer == 0 ) or \
        (opcion_usuario == 2 and opcion_computer == 1):
        print("Ganaste")
    #piedra --> tijeras
    #papel --> piedra
    #tijeras --> papel
    else:
        print("Perdiste")

else:
    print("Escribe una opción valida")

# #Imprime la opcion del usuario
# if opciones[opcion_usuario] == "Piedra":
#     print(piedra)
# elif opciones[opcion_usuario] == "Papel":
#     print(papel)
# else:
#     print(tijeras)

# #Imprime la opcion de la computadora
# if opciones[opcion_computer] == "Piedra":
#     print(piedra)
# elif opciones[opcion_computer] == "Papel":
#     print(papel)
# else:
#     print(tijeras)

# #Valida quien gana 
# if opcion_usuario == 0 and opcion_computer == 2:
#     print("Ganaste")
# elif opcion_computer == 0 and opcion_usuario == 2:
#     print("Perdiste")
# elif opcion_computer > opcion_usuario:
#     print("Perdiste")
# elif opcion_usuario > opcion_computer:
#     print("Ganaste")
# elif opcion_computer == opcion_usuario:
#     print("Empataron intenta de nuevo")
# else:
#     print("Coloca una opción Valida")
