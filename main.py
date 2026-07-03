import random

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
longitud = int(input("Que longitud deseas en tu contraseña?"))
contrasenna = ""


for i in range(longitud):
    caracter = random.choice(caracteres)
    contrasenna += caracter

print(contrasenna)
