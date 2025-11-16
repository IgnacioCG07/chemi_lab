from typing import List, Dict


def generar_ejercicios_basicos(
    formulas_reactivos: List[str],
    datos_reaccion: Dict,
) -> List[Dict[str, str]]:
    """
    Crea preguntas simples de opción múltiple a partir de la reacción.
    """
    tipo = datos_reaccion.get("tipo", "Reacción química")
    ecuacion = datos_reaccion.get("ecuacion", "")
    productos = datos_reaccion.get("productos", [])

    ejercicios: List[Dict[str, str]] = []

    # Ejercicio 1: tipo de reacción
    ejercicios.append({
        "pregunta": (
            f"Al mezclar {' + '.join(formulas_reactivos)}, "
            f"¿a qué tipo de reacción corresponde principalmente?"
        ),
        "alternativas": (
            f"a) {tipo}\n"
            "b) Reacción de síntesis\n"
            "c) Reacción de descomposición\n"
            "d) No ocurre ninguna reacción"
        ),
        "respuesta_correcta": "a",
        "explicacion": "Según el modelo de Chemi-Lab, esta reacción se clasifica como: " + tipo,
    })

    # Ejercicio 2: productos
    if productos:
        ejercicios.append({
            "pregunta": (
                f"En la reacción: {ecuacion}\n"
                "¿Cuál de las siguientes sustancias es un producto?"
            ),
            "alternativas": (
                f"a) {productos[0]}\n"
                "b) Uno de los reactivos iniciales\n"
                "c) Agua destilada pura (sin reacción)\n"
                "d) Ninguna de las anteriores"
            ),
            "respuesta_correcta": "a",
            "explicacion": "Un producto es una sustancia que aparece al lado derecho de la ecuación.",
        })

    return ejercicios