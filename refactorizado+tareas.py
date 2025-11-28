Nombre1 = input("¿Como se llama el Jugador1?: ")
Nombre2 = input("¿Como se llama el Jugador2?: ")

Jugador1= input(f"¡Hola {Nombre1} ¿Que eliges? ¿Piedra, Papel o Tijeras?: ").lower()
Jugador2= input(f"¡Hola {Nombre2} ¿Que eliges? ¿Piedra, Papel o Tijeras?: ").lower()


Condicion1 = Jugador1 == "Piedra" and Jugador2 == "Tijeras"
Condicion2 = Jugador1 == "Papel" and Jugador2 == "Piedra"
Condicion3 = Jugador1 == "Tijeras" and Jugador2 == "Papel"

if Jugador1 == Jugador2:
    print("Ha sido un empate")
elif Condicion1 or Condicion2 or Condicion3:
    print("¡Ha ganado Jugador1!")
else:
    print("¡Ha ganado Jugador2!")