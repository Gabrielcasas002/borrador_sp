from funciones_csv import *
import re

def validar_reconstruir_diccionario(bandera: bool):

    if bandera == False:
        print("Diccionario reconstruido para el juego con exito !!!")
    else:
        print("No se puedo reconstruir el diccionario para el juego.")


def crear_estructura_base() -> list:
    """_summary_

    Returns:
        list: Retorna una lista que representa la estructura base del diccionario del juego.
    """

    lista = []
    lista_banderas = [False, False, False]

    for i in range(5):
        lista.append({
            "nivel": i + 1,
            "estado_comodines": lista_banderas,
            "partidas": []
        })

    return lista


def extraer_letras(cadena: str) -> list:
    """_summary_

    Args:
        cadena (str): String recibido por parametro que a las letras del juego.

    Returns:
        list: Retorna una lista con las letras del juego.
    """

    letras = []

    for i in range(len(cadena)):
        if cadena[i] != " ":
            letras.append(cadena[i])

    return letras


def validar_nivel(texto: str) -> int|None:
    """_summary_

    Args:
        texto (str): Recibe un string que represanta al numero del nivel.

    Returns:
        int|None: Si se transforma el string y es un numero entero, la funcion lo retorna. caso contrario, retorna None. 
    """

    nivel_valido = None

    try:
        nivel = int(texto)
        if 1 <= nivel and nivel <= 5:
            nivel_valido = nivel
    except:
        nivel_valido = None

    return nivel_valido


def procesar_linea(linea: str) -> dict:
    """_summary_

    Args:
        linea (str): String recibido por parametro que fue extraido de un archivo csv.

    Returns:
        dict: La funcion retorna esa linea en un diccionario. guardando cada uno de sus datos en diferentes keys.
    """

    resultado = {"error": False, "nivel": None, "partida": None}

    try:
        registro = re.split(",|\n", linea)

        if len(registro) < 3:
            resultado["error"] = True
        else:
            nivel = validar_nivel(registro[0])

            if nivel == None:
                resultado["error"] = True
            else:
                letras = extraer_letras(registro[1])
                palabras = armar_palabras("", registro[2])

                resultado["nivel"] = nivel
                resultado["partida"] = {
                    "letras": letras,
                    "palabras": palabras
                }

    except:
        resultado["error"] = True

    return resultado


def reconstruir_diccionario(path: str) -> list:
    """_summary_

    Args:
        path (str): String recibido por parametro que representa al path de un archivo csv.

    Returns:
        list: La funcion abre ese path para guardar cada uno de sus datos en una lista de diccionarios.
    """
    
    lista_final = crear_estructura_base()
    hubo_error = False

    try:
        with open(path, "r", encoding="utf8") as archivo:

            for linea in archivo:
                resultado = procesar_linea(linea)

                if resultado["error"]:
                    hubo_error = True
                else:
                    nivel = resultado["nivel"]
                    partida = resultado["partida"]
                    lista_final[nivel - 1]["partidas"].append(partida)

    except:
        hubo_error = True

    validar_reconstruir_diccionario(hubo_error)

    return lista_final