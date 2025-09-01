import random


numero_secreto= random.randint(1,101)
adivinado=False
cant_intentos=0
cant_max_intentos=5
print("Bienvenido al juego de adivinar el nro secreto!")

while not adivinado:
    if not cant_intentos < cant_max_intentos:
        print("Game over!")
        break
    
    entrada=input("Introduce un numero del 1 al 100: ")
    numero= int (entrada) #lo casteamos
    if numero == numero_secreto:
        print("Felicitaciones, hay ganado el juego!")
        adivinado = True #para terminar el loop
    elif numero > numero_secreto:
        print("Es mas bajo")
    else:
        print ("Es mas alto")
    cant_intentos +=1

