Nombre1 = input("¿Cómo se llama el Jugador 1?: ")
Nombre2 = input("¿Cómo se llama el Jugador 2?: ")

victorias_j1 = 0
victorias_j2 = 0
ronda = 1

print(f"¡{Nombre1} vs {Nombre2} - Mejor de 3!")

while ronda <= 3:
    print(f"\n--- Ronda {ronda} ---")
    
    Jugador1 = input(f"{Nombre1}, ¿Qué eliges? ¿Piedra, Papel o Tijeras?: ").lower()
    Jugador2 = input(f"{Nombre2}, ¿Qué eliges? ¿Piedra, Papel o Tijeras?: ").lower()

    # Determinar ganador de la ronda
    if Jugador1 == Jugador2:
        print("¡Empate!")
    elif (Jugador1 == "piedra" and Jugador2 == "tijeras") or \
         (Jugador1 == "papel" and Jugador2 == "piedra") or \
         (Jugador1 == "tijeras" and Jugador2 == "papel"):
        print(f"¡{Nombre1} gana esta ronda!")
        victorias_j1 += 1
    else:
        print(f"¡{Nombre2} gana esta ronda!")
        victorias_j2 += 1
    
    ronda += 1

# Resultado final
print(f"\n--- RESULTADO FINAL ---")
print(f"{Nombre1}: {victorias_j1} victorias")
print(f"{Nombre2}: {victorias_j2} victorias")

if victorias_j1 > victorias_j2:
    print(f"¡{Nombre1} es el GANADOR! 🏆")
elif victorias_j2 > victorias_j1:
    print(f"¡{Nombre2} es el GANADOR! 🏆")
else:
    print("¡EMPATE! 🤝")