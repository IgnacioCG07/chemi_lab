from typing import List, Dict
from .modelos import Sustancia


def generar_explicacion(
    formulas_reactivos: List[str],
    datos_reaccion: Dict,
    productos: List[Sustancia],
) -> str:
    """
    Genera una explicación en lenguaje simple para estudiantes de colegio.
    """
    tipo = datos_reaccion.get("tipo", "Reacción química")
    categoria = datos_reaccion.get("categoria", "")

    reactivos_txt = " + ".join(formulas_reactivos)
    productos_txt = " + ".join([p.formula for p in productos])

    base = (
        f"En esta simulación mezclamos: {reactivos_txt}.\n"
        f"Según el modelo de Chemi-Lab, ocurre una reacción de tipo: {tipo}.\n"
        f"Los productos formados son: {productos_txt}.\n\n"
    )

    # Texto adaptado según categoría
    if categoria == "laboratorio_seguro":
        extra = (
            "Este tipo de reacción es muy común en los laboratorios escolares. "
            "Un ácido reacciona con una base para formar una sal y agua. "
            "Sirve para introducir el concepto de neutralización y pH.\n"
        )
    elif categoria == "mezcla_domestica_peligrosa":
        extra = (
            "Esta mezcla es conocida por ser peligrosa en la vida cotidiana. "
            "Cuando se mezcla cloro doméstico con vinagre, se puede liberar gas cloro, "
            "que es tóxico para las vías respiratorias. Por eso nunca se deben "
            "mezclar productos de limpieza sin saber qué contienen.\n"
        )
    elif categoria == "combustion":
        extra = (
            "La combustión es una reacción donde una sustancia (generalmente que contiene carbono e hidrógeno) "
            "reacciona con oxígeno. Se liberan energía y se forman dióxido de carbono y agua. "
            "Es un ejemplo clave para hablar de energía química y contaminación.\n"
        )
    else:
        extra = (
            "Este ejemplo puede usarse para analizar qué tipo de reacción ocurre, "
            "identificar reactivos y productos, y practicar el balanceo de ecuaciones.\n"
        )

    cierre = (
        "Puedes usar este resultado para responder preguntas como:\n"
        "- ¿A qué tipo de reacción corresponde?\n"
        "- ¿Cuáles son los productos?\n"
        "- ¿Qué precauciones de seguridad serían necesarias?\n"
    )

    return base + extra + "\n" + cierre