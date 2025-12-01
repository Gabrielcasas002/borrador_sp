from funciones_jugar_tateti import *

def usar_comodin_tateti(estado_bandera: dict, resultado_partida: bool, estadisticas: dict) -> bool:
    """summary

    Permite usar el comodin extra (Tateti) que consiste en jugar una partida de Tateti contra la maquina
    si el usuario la gana, se le suman 500 puntos, pero si pierde o empata se reinicia el nivel.

    Args:
        estado_bandera (dict): Diccionario que tiene una bandera del comodin para indicar si se uso o no anteriormente
        resultado_partida (bool): Estado actual de la partida. Se actualiza segun quien gano el Tateti
        estadisticas (dict): Diccionario de estadisticas del juego de descifrar palabras

    Returns:
        bool: Retorna True si el usuario gano la partida de Tateti
              Retorna False si el usuario empato o perdio la partida de tateti
    """
    
    if estado_bandera[2] == False:
        estado_bandera[2] = True

        valor = jugar_tateti(grilla)

        if valor == 1: 
            estadisticas["Puntuacion Total"] += 450
            resultado_partida = True
            print("\nGanaste 500 puntos")
            print("Pasaste a la siguiente ronda\n")

        elif valor == 2: 
            resultado_partida = False
            print("\nPerdiste. Reiniciando el nivel...")
            
            os.system("pause")
            os.system("cls")

        else:
            print("\nEmpate ! Reiniciando el nivel...")
            resultado_partida = False
    
            os.system("pause")
            os.system("cls")
    
    else:
        print(f"El comodin 3 -Jugar Tateti- Ya fue usado")

    
    return resultado_partida