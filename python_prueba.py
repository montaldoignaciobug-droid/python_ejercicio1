#Pide la edad de un pasajero.
#Clasifícalo así:
#• Menor de 12 años → "Niño: pasa gratis"
#• Entre 12 y 17 → "Adolescente: media tarifa"
#• Entre 18 y 64 → "Adulto: tarifa completa"
#• 65 o más → "Adulto mayor: media tarifa"

print("=======CALIFICADOR DE EDAD=======\n")
edad = int(input("Ingrese su edad: "))

if edad < 12:
    print("Niño: pasa gratis")

elif edad >= 12 and edad <= 17:
    print("Adolescente: media tarifa")

elif edad >= 18 and edad <= 64:
    print("Adulto: tarifa completa")

else:
    print("Adulto mayor: media tarifa")

print("\n================================")
