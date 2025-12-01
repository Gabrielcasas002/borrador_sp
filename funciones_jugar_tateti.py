from generales_tateti import *
from recorrer_tateti import * 
import os

grilla = crear_matriz(3, 3, "_")

def jugar_tateti(grilla: list) -> int:
    """_summary_

    Inicia una partida de Tateti entre el usuario y la maquina

    La funcion alterna turnos entre el usuario y la maquina. El juego termina hasta que uno de los gane,
    o se llene el tableo (empate)

    Args:
        grilla (list): Matriz 3x3 que representa el tablero del juego

    Returns:
        int: Entero que representa quien gano la partida
             Retorna "1" si gano el usuario
             Retorna "2" si gano la mquina
             Retorna "3" si empataron la partida
    """
    bandera = True
    maquina = True
    Ganador = 0

    while bandera == True:
        os.system("cls")
        mostrar_matriz(grilla)

        if estado_partida(grilla) == False:
            Ganador = 2
            bandera = False
            break
        
        if ingresar_jugada(grilla) == False:
            os.system("cls")
            print("Error... vuelva a intentarlo más tarde")
            bandera = False
            break
        
        os.system("cls")

        if estado_partida(grilla) == False:
            mostrar_matriz(grilla)
            Ganador = 1
            break
        
        if tablero_lleno(grilla) == True:
            print("\nEmpate, no hay más espacios.")
            mostrar_matriz(grilla)
            bandera = False
            break

        while maquina:
            maquina = ingresar_maquina(grilla)
        maquina = True
    
    return Ganador
        
def ingresar_jugada(grilla: list) -> bool:
    """_summary_

    Funcion que permite que el usuario ingrese su jugada en la grilla

    El jugador selecciona una fila y columna, y la funcion valida si 
    la casilla esta disponible, y marca con "X" la casilla. En caso de estar ocupada, o 
    el usuario seleccione una fila o columna invalida, tiene 3 reintentos para hacer un 
    ingreso valido.

    Args:
        grilla (list): Matriz 3x3 que representa el tablero del juego

    Returns:
        bool: Retorna True si la jugada se realizo correctamente
              Retorna False si hubo un error al ingresar y se terminaron los reintentos
    """
    contador = 0
    reintentos = 3
    
    ingreso_valido = True

    fila = get_int("En qué fila queres ingresar: ", "Error, esa fila no existe", 0, 2, 3)
    columna = get_int("En qué columna queres ingresar: ", "Error, esa columna no existe", 0, 2, 3)

    while grilla[fila][columna] != "_" and contador < reintentos:
        contador += 1

        if contador < reintentos:
            print(f"La casilla está ocupada. Te quedan {reintentos - contador} reintentos.")
            fila = get_int("Vuelva a ingresar otra fila: ", "Error, esa fila no existe", 0, 2, 3)
            columna = get_int("Vuelva a ingresar otra columna: ", "Error, esa columna no existe", 0, 2, 3)
        else:
            print("Te quedaste sin reintentos 💀")
            ingreso_valido = False

    if ingreso_valido == True:
        grilla[fila][columna] = "X"

    return ingreso_valido
        
#jugar_tateti(grilla)