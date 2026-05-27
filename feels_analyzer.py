"""FeelsAnalyzer

Pequeño script para analizar sentimientos de una frase usando TextBlob.
"""

import textblob


def entrada_texto():
    """Solicita una frase al usuario y la devuelve.
    """
    entrada_del_usuario = input("Escribe la frase que deseas analizar: ")
    return entrada_del_usuario


def validacion_texto(entrada_del_usuario):
    """Valida que la entrada no sea una cadena vacía o solo espacios.

    Args:
        entrada_del_usuario (str): Texto a validar.

    Returns:
        bool: True si la entrada contiene al menos un carácter no-espacio.
    """
    entrada_del_usuario = entrada_del_usuario.strip()
    boolean_validacion = bool(entrada_del_usuario)
    return boolean_validacion


def analisis_texto(entrada_del_usuario):    
    """Analiza la polaridad del texto usando TextBlob.

    La polaridad es un valor en el rango [-1.0, 1.0]. El código usa
    umbrales simples (> 0.1 / < -0.1) para asignar etiquetas:
    - "Positivo" cuando polaridad > 0.1
    - "Negativo" cuando polaridad < -0.1
    - "Neutral" en el resto de casos

    Args:
        entrada_del_usuario (str): Texto a analizar.

    Returns:
        dict: Diccionario con claves "Polaridad" y "Etiqueta".
    """
    analisis = textblob.TextBlob(entrada_del_usuario)
    polaridad_texto = analisis.sentiment.polarity
    if polaridad_texto > 0.1:
        etiqueta_polaridad = "Positivo"
    elif polaridad_texto < -0.1:
        etiqueta_polaridad = "Negativo"
    else:
        etiqueta_polaridad = "Neutral"

    diccionario_resultado = {
        "Polaridad": polaridad_texto,
        "Etiqueta": etiqueta_polaridad
    }

    return diccionario_resultado


def salida_texto(diccionario_resultado):
    """Imprime el resultado final de forma legible.

    Usa `get` en el diccionario para evitar errores si faltase alguna clave.
    """
    print("El resultado del análisis es: ", diccionario_resultado.get("Etiqueta"), "(", diccionario_resultado.get("Polaridad"), ")")


def main():
    """Flujo principal: entrada, validación, análisis y salida."""
    entrada_del_usuario = entrada_texto()
    while not validacion_texto(entrada_del_usuario):
            print("Error: Por favor ingresa una frase válida.")
            entrada_del_usuario = entrada_texto()
    diccionario_resultado = analisis_texto(entrada_del_usuario)
    salida_texto(diccionario_resultado)


if __name__ == "__main__":
    main()