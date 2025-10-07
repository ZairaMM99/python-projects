print("---Bienvenido al Parque de Diversiones---")
estatura = int(input("¿Cuál es tu estatura en cm?"))
factura = 0
if estatura >= 120:
    edad = int(input("¿Cuál es tu edad?"))
    #if edad >= 45 and edad <= 55:
     #       factura = 0
    # else:
    if edad <= 12:
        factura = 5
        print("Pagas $5.")
    elif edad <= 18:
        factura = 7
        print("Pagas $7.")
    elif edad >= 45 and edad <= 55: #45 <= edad <= 55:
        print("Todo es gratis, disfrute su estancia")
        #pass
    else:
        factura = 12
        print("Pagas $12.")

        foto = input("¿Cuieres que se te haga una foto, contesta Y para Si, N para No?")
        if foto == "Y":
            factura += 3
    
    print(f"Tu factura total es ${factura}")
else:
    print("Lo siento no puedes subir")
