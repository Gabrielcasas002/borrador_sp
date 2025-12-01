from archivos_json import actualizar_usuario_estadisticas

def limpiar_estadisticas(estadisticas: dict):
    """summary

    Reinicia las estadisticas a 0 al iniciar una partida

    Args:
        estadisticas (dict): Diccionario que contiene las estadisticas actuales del usuario
    """
    estadisticas["Puntuacion Total"] = 0
    estadisticas["Ingresos incorrectos"] = 0
    estadisticas["Tiempo restante total en segundos"] = 0
    estadisticas["Tiempo entre niveles"] = 0
    estadisticas["Tiempo promedio entre niveles"] = 0


def cargar_estadisticas(usuario: dict) -> dict:
    """summary

    Carga las estadisticas guardadas en el Json del usuario que se loguea

    Args:
        usuario (dict): Diccionario que contiene las estadisticas del usuario

    Returns:
        dict: Un nuevo diccionario que contiene las estadisticas del usuario
    """
    estadisticas = {
        "Puntuacion Total": usuario["Puntuacion Total"],
        "Ingresos incorrectos": usuario["Ingresos incorrectos"],
        "Tiempo restante total en segundos": usuario["Tiempo restante total en segundos"],
        "Tiempo entre niveles": usuario["Tiempo entre niveles"],
        "Tiempo promedio entre niveles": usuario["Tiempo promedio entre niveles"]
            }
    
    return estadisticas

def actualizar_estadisticas(usuario: dict, estadisticas: dict):
    """summary

    Actualiza las estadisticas del usuario con los resultados de la ultima partida, y las guarda en el Json

    Args:
        usuario (dict): Diccionario del usuario con sus estadisticas
        estadisticas (dict): Diccionario de estadisticas con los datos de la partida jugada recientemente
    """

    usuario["Puntuacion Total"] = estadisticas["Puntuacion Total"]
    usuario["Ingresos incorrectos"] = estadisticas["Ingresos incorrectos"]
    usuario["Tiempo restante total en segundos"] = estadisticas["Tiempo restante total en segundos"]
    usuario["Tiempo entre niveles"] = estadisticas["Tiempo entre niveles"]
    usuario["Tiempo promedio entre niveles"] = estadisticas["Tiempo promedio entre niveles"]

    actualizar_usuario_estadisticas(usuario, "usuariosprueba.json")