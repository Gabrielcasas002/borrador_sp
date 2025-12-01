def verificar_cadena(cadena: str) -> bool:
    """_summary_

    Verifica si una cadena tiene la combinacion para ganar la partida de tateti "XXX" o "OOO"

    Args:
        cadena (str): Cadena recibida como parametro a verificar

    Returns:
        bool: Retorna True si no hay un ganador
              Retorna False si hay un ganador
    """
    bandera = True

    if cadena == "XXX":
        print("El Jugador gano la partida")
        bandera = False

    elif cadena == "OOO":
        print("La Maquina gano la partida")
        bandera = False

    return bandera


def verificar_diagonal(grilla: list) -> bool:
    """_summary_

    Recorre y verifica la diagonal de la grilla para ver si alguien gano la partida
    
    Args:
        grilla (list): Matriz 3x3 que representa la grilla de la partida

    Returns:
        bool: Retorna True si no gano nadie
              Retorna False si gano alguno de los dos
    """
    bandera = True

    cadena = ""
    for i in range(len(grilla)):
        if grilla[i][i] == "X":
            cadena += grilla[i][i]
        
        elif grilla[i][i] == "O":
            cadena += grilla[i][i]
    

    bandera = verificar_cadena(cadena)
    
    return bandera


def verificar_diagonal_inversa(matriz: list) -> bool:
    """_summary_

    Recorre la diagonal inversa, y verifica si alguien gano la partida

    Args:
        matriz (list): Matriz 3x3 que representa el tablero del juego

    Returns:
        bool: Retorna True si no gano nadie
              Retorna False si gano alguno de los dos
    """
    cadena = ""
    for i in range(len(matriz)):
        if matriz[i][2-i] == "X":
            cadena += "X"
        
        elif matriz[i][2-i] == "O":
            cadena += "O"
        
    bandera = verificar_cadena(cadena)

    return bandera


def recorrer_filas(matriz: list, fila: int) -> str:
    """_summary_

    Recorre las filas y arma una cadena de "X" o "O"

    Args:
        matriz (list): matriz 3x3 que representa el tablero del juego
        fila (int): Indice de la fila a recorrer

    Returns:
        str: Cadena formada segun las "X" o "O" encontradas en la fila
    """
    
    cadena = ""
    for i in range(len(matriz[0])):

        if matriz[fila][i] == "X":
            cadena += matriz[fila][i]
            
        elif matriz[fila][i] == "O":
            cadena += matriz[fila][i]

    return cadena


def recorrer_columnas(matriz: list, columna: int) -> str:
    """_summary_

    Recorre una columna y arma una cadena segun las "X" o "O" encontradas

    Args:
        matriz (list): matriz 3x3 que representa el tablero del juego
        columna (int): Indice de la columna a recorrer

    Returns:
        str: Cadena formada segun las "X" o "O" encontradas en la columna
    """

    cadena = ""
    for i in range(len(matriz)):

        if matriz[i][columna] == "X":
            cadena += matriz[i][columna]

        elif matriz[i][columna] == "O":
            cadena += matriz[i][columna]
    
    return cadena


def verificar_filas(grilla: list) -> bool:
    """_summary_

    Verifica cada fila del tablero para ver si en alguna se encuentra la combinacion ganadora

    Args:
        grilla (list): Matriz 3x3 que representa la grilla del juego

    Returns:
        bool: Retorna True si no gano nadie
              Retorna False si gano alguno de los dos
    """
    for i in range(len(grilla) - 1):
        cadena_filas = recorrer_filas(grilla, i)

        bandera = verificar_cadena(cadena_filas)
        if bandera == False:
            break

    return bandera


def verificar_columnas(grilla: list) -> bool:
    """_summary_

    Verifica cada columna del tablero para ver si en alguna se encuentra la combinacion ganadora

    Args:
        grilla (list): Matriz 3x3 que representa la grilla del juego

    Returns:
        bool: Retorna True si no gano nadie
              Retorna False si gano alguno de los dos
    """
    
    for i in range(len(grilla[0])):
        cadena_columna = recorrer_columnas(grilla, i)

        bandera = verificar_cadena(cadena_columna)
        if bandera == False:
            break

    return bandera
