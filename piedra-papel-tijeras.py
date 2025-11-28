Jugador1= input("¡Hola Jugador1! ¿Que eliges? ¿Piedra, Papel o Tijeras: ")
Jugador2= input("¡Hola Jugador2! ¿Que eliges? ¿Piedra, Papel o Tijeras?: ")

if Jugador1 == Jugador2:
    print("Ha sido un empate")
elif (Jugador1 == "Piedra" and Jugador2 == "Tijeras") or (Jugador1 == "Papel" and Jugador2 == "Piedra") or (Jugador1 == "Tijeras" and Jugador2 =="Papel"):
    print("¡Ha ganado Jugador1!")
else:
    print("¡Ha ganado Jugador2!")
