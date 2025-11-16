from datetime import datetime
from typing import List

from .motor_reacciones import simular_reaccion


# Algunas combinaciones típicas para generar ejercicios de ejemplo
REACCIONES_POR_DEFECTO: List[List[str]] = [
    ["HCl", "NaOH"],       # Neutralización
    ["NaClO", "CH3COOH"],  # Mezcla doméstica peligrosa
    ["CH4", "O2"],         # Combustión
]


def generar_guia_ejercicios(nombre_archivo: str) -> None:
    """
    Genera una guía de ejercicios simple en un archivo de texto.
    Pensado para que el profesor luego lo pueda formatear o pasar a PDF.
    """
    lineas: List[str] = []

    lineas.append("CHEMI-LAB - GUÍA DE EJERCICIOS DE QUÍMICA")
    lineas.append("=========================================")
    lineas.append(f"Fecha de generación: {datetime.now().strftime('%d-%m-%Y %H:%M')}")
    lineas.append("")
    lineas.append("Instrucciones generales:")
    lineas.append("- Responde las preguntas usando tus conocimientos de Química.")
    lineas.append("- Puedes usar el simulador Chemi-Lab para ayudarte a visualizar las reacciones.")
    lineas.append("")

    numero_pregunta = 1

    for formulas in REACCIONES_POR_DEFECTO:
        result = simular_reaccion(formulas)

        lineas.append("=" * 40)
        lineas.append(f"Reacción generada a partir de: {', '.join(formulas)}")
        lineas.append("=" * 40)
        lineas.append("")

        if not result.reaccion_ocurre:
            # Igual podemos generar una pregunta teórica
            lineas.append(f"Pregunta {numero_pregunta}:")
            lineas.append(
                f"¿Por qué podría ser que, al mezclar {', '.join(formulas)}, "
                "no se observe una reacción química evidente?"
            )
            lineas.append("Respuesta: ____________________________________________")
            lineas.append("")
            numero_pregunta += 1
            continue

        # Pregunta 1: tipo de reacción
        lineas.append(f"Pregunta {numero_pregunta}: Tipo de reacción")
        lineas.append(
            f"Al mezclar {', '.join(formulas)}, ¿a qué tipo de reacción corresponde principalmente?"
        )
        lineas.append("a) Síntesis")
        lineas.append("b) Descomposición")
        lineas.append("c) Sustitución simple")
        lineas.append(f"d) {result.tipo_reaccion or 'Reacción ácido–base'}")
        lineas.append("Respuesta: __________")
        lineas.append("")
        numero_pregunta += 1

        # Pregunta 2: productos
        if result.productos:
            nombres_productos = ", ".join([p.formula for p in result.productos])
            lineas.append(f"Pregunta {numero_pregunta}: Productos de la reacción")
            lineas.append("Escribe los productos principales que se forman en la reacción:")
            lineas.append(f"Reacción: {result.ecuacion_balanceada}")
            lineas.append("Respuesta: ____________________________________________")
            lineas.append("")
            numero_pregunta += 1

        # Pregunta 3: seguridad
        if result.nivel_peligro:
            lineas.append(f"Pregunta {numero_pregunta}: Seguridad en el laboratorio")
            lineas.append(
                f"El nivel de peligro estimado para esta mezcla es: {result.nivel_peligro}."
            )
            lineas.append("¿Qué medidas de seguridad crees que son necesarias?")
            lineas.append("Respuesta: ____________________________________________")
            lineas.append("")
            numero_pregunta += 1

    # Guardar archivo
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        for linea in lineas:
            f.write(linea + "\n")