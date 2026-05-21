# Paso 1: solicitar al usuario que ingrese la edad del cliente

edad=int(input("Por favor ingrese su edad"))

#Paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca

permitido = True if edad >= 18 else False #TERNARIO

#Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca

if permitido:
    print("Puedes ingresar a la discoteca")
else:
    print("Lo sentimos, los menores de edad no pueden pasar a la discoteca")


