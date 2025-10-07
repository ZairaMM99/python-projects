print("---Bienvenido a La Pizzeria---")
size = input("Por favor elija el tamaño de la pizza: Small(S), Medium(M) y Large(L):")
peperoni = input("¿Quiere Peperoni en su pizza para SI coloque (Y), para No coloque (N)?:")
extra_cheese = input("¿Quieres queso extra en tu pizza para SI coloque (Y), para No coloque (N)?:")

total_factura = 0

# if size == "S":
#     total_factura += 15
# elif size == "M":
#     total_factura += 20
# elif size == "L":
#     total_factura += 25
# else:
#     "Escriniste una opción incorrecta."

# if peperoni == "Y":
#     if size == "S":
#         total_factura += 2
#     else:
#         total_factura += 3

if size == "S":
    #Costo $15
    total_factura = 15
    if peperoni == "Y":
        total_factura += 2
elif size == "M":
    #Costo $20
    total_factura = 20
    if peperoni == "Y":
        total_factura += 3
else:
    #Costo Large $25
    total_factura = 25
    if peperoni == "Y":
        total_factura += 3

if extra_cheese == "Y":
    total_factura += 1
print(f"El total de tu factura es ${total_factura}")

