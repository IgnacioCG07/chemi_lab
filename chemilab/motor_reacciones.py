# chemilab/motor_reacciones.py

from typing import List, Tuple, Dict
from .modelos import Sustancia, ResultadoSimulacion
from .explicador import generar_explicacion
from .ejercicios import generar_ejercicios_basicos

# ===============================
# CONFIGURACIÓN DE MODO AVANZADO
# ===============================
# False = nivel escolar
# True  = nivel universitario
MODO_AVANZADO: bool = False


def _ordenar_reactivos(formulas: List[str]) -> Tuple[str, ...]:
    """Devuelve una tupla ordenada de fórmulas para usar como clave."""
    return tuple(sorted(formulas))


# -------------------------
# SUSTANCIAS CONOCIDAS
# -------------------------

SUSTANCIAS_CONOCIDAS: Dict[str, Sustancia] = {
    "HCl": Sustancia("HCl", "ácido clorhídrico", "aq"),
    "NaOH": Sustancia("NaOH", "hidróxido de sodio", "aq"),
    "NaCl": Sustancia("NaCl", "cloruro de sodio", "aq"),
    "H2O": Sustancia("H2O", "agua", "l"),
    "C2H5OH": Sustancia("C2H5OH", "alcohol (etanol)", "l"),
    "NaClO": Sustancia("NaClO", "cloro doméstico", "aq"),
    "CH3COOH": Sustancia("CH3COOH", "vinagre (ácido acético)", "aq"),
    "CO2": Sustancia("CO2", "dióxido de carbono", "g"),
    "O2": Sustancia("O2", "oxígeno", "g"),
    "CH4": Sustancia("CH4", "metano", "g"),
    "CO": Sustancia("CO", "monóxido de carbono", "g"),
    "NH3": Sustancia("NH3", "amoníaco", "g"),

    # Sustancias avanzadas (universitarias)
    "H2CO3": Sustancia("H2CO3", "ácido carbónico", "aq"),
    "HCO3-": Sustancia("HCO3-", "ion bicarbonato", "aq"),
    "CO3--": Sustancia("CO3--", "ion carbonato", "aq"),
    "H3O+": Sustancia("H3O+", "ion hidronio", "aq"),
    "H+": Sustancia("H+", "protón en solución", "aq"),
    "OH-": Sustancia("OH-", "ion hidróxido", "aq"),
}


# -------------------------
# REACCIONES BASE (ESCOLAR)
# -------------------------

BASE_REACCIONES_ESCOLAR: Dict[Tuple[str, ...], Dict] = {
    # Neutralización clásica: ácido fuerte + base fuerte
    _ordenar_reactivos(["HCl", "NaOH"]): {
        "tipo": "Ácido–base (neutralización)",
        "productos": ["NaCl", "H2O"],
        "ecuacion": "HCl + NaOH → NaCl + H2O",
        "peligro": "Bajo",
        "categoria": "laboratorio_seguro",
    },

    # Mezcla doméstica peligrosa: cloro + vinagre
    _ordenar_reactivos(["NaClO", "CH3COOH"]): {
        "tipo": "Reacción ácido–base con liberación de gas tóxico",
        "productos": ["Cl2", "H2O", "NaCH3COO"],  # simplificado
        "ecuacion": "NaClO + 2 CH3COOH → Cl2 + H2O + 2 NaCH3COO (simplificada)",
        "peligro": "Alto",
        "categoria": "mezcla_domestica_peligrosa",
    },

    # Combustión simple de metano
    _ordenar_reactivos(["CH4", "O2"]): {
        "tipo": "Combustión",
        "productos": ["CO2", "H2O"],
        "ecuacion": "CH4 + 2 O2 → CO2 + 2 H2O",
        "peligro": "Medio",
        "categoria": "combustion",
    },
}


# -------------------------
# REACCIONES AVANZADAS
# -------------------------

BASE_REACCIONES_AVANZADAS: Dict[Tuple[str, ...], Dict] = {
    # CO2 + H2O ⇌ H2CO3 (hidratación, reacción débil)
    _ordenar_reactivos(["H2O", "CO2"]): {
        "tipo": "Hidratación de CO2 y formación de ácido carbónico",
        "productos": ["H2CO3"],
        "ecuacion": "H2O + CO2 ⇌ H2CO3",
        "peligro": "Bajo",
        "categoria": "universitario_equilibrio",
    },

    # H2CO3 ⇌ H+ + HCO3- (1ª disociación)
    _ordenar_reactivos(["H2CO3"]): {
        "tipo": "Disociación de ácido débil (1ª etapa)",
        "productos": ["H+", "HCO3-"],
        "ecuacion": "H2CO3 ⇌ H+ + HCO3-",
        "peligro": "Bajo",
        "categoria": "universitario_equilibrio",
    },

    # HCO3- ⇌ H+ + CO3-- (2ª disociación)
    _ordenar_reactivos(["HCO3-"]): {
        "tipo": "Segunda disociación del ácido carbónico",
        "productos": ["H+", "CO3--"],
        "ecuacion": "HCO3- ⇌ H+ + CO3--",
        "peligro": "Bajo",
        "categoria": "universitario_equilibrio",
    },
}


# Este diccionario es el que realmente usa el simulador
BASE_REACCIONES: Dict[Tuple[str, ...], Dict] = {}


def actualizar_modo_avanzado(modo: bool) -> None:
    """
    Activa o desactiva el modo avanzado (universitario) y
    reconstruye la base de reacciones.
    """
    global MODO_AVANZADO, BASE_REACCIONES
    MODO_AVANZADO = modo

    # Empezamos siempre desde las reacciones escolares
    BASE_REACCIONES = dict(BASE_REACCIONES_ESCOLAR)

    # Si está activo el modo avanzado, agregamos las universitarias
    if MODO_AVANZADO:
        BASE_REACCIONES.update(BASE_REACCIONES_AVANZADAS)


# Inicializamos la base de reacciones con el modo actual
actualizar_modo_avanzado(MODO_AVANZADO)


# -------------------------
# SIMULACIÓN DE REACCIÓN
# -------------------------

def simular_reaccion(formulas_reactivos: List[str]) -> ResultadoSimulacion:
    """
    Simula una reacción dada una lista de fórmulas de reactivos.
    Ej: ["HCl", "NaOH"]
    """
    if not formulas_reactivos or len(formulas_reactivos) < 2:
        return ResultadoSimulacion(
            reaccion_ocurre=False,
            explicacion="Para simular una reacción necesitas al menos dos sustancias.",
        )

    clave = _ordenar_reactivos(formulas_reactivos)
    datos = BASE_REACCIONES.get(clave)

    if datos is None:
        # No tenemos regla: asumimos que no reaccionan (desde el punto de vista del simulador)
        explicacion = (
            "Según la base de conocimientos de Chemi-Lab, "
            "no se registra una reacción típica entre estas sustancias. "
            "Esto no significa que en la realidad nunca reaccionen, "
            "pero no es una reacción estándar para el nivel configurado."
        )
        return ResultadoSimulacion(
            reaccion_ocurre=False,
            explicacion=explicacion,
            nivel_peligro="Desconocido",
        )

    # Convertir fórmulas de productos a objetos Sustancia (si se conocen)
    productos_sustancias: List[Sustancia] = []
    for f in datos["productos"]:
        if f in SUSTANCIAS_CONOCIDAS:
            productos_sustancias.append(SUSTANCIAS_CONOCIDAS[f])
        else:
            productos_sustancias.append(Sustancia(f, f, None))

    explicacion = generar_explicacion(
        formulas_reactivos=formulas_reactivos,
        datos_reaccion=datos,
        productos=productos_sustancias,
    )

    ejercicios = generar_ejercicios_basicos(
        formulas_reactivos=formulas_reactivos,
        datos_reaccion=datos,
    )

    return ResultadoSimulacion(
        reaccion_ocurre=True,
        tipo_reaccion=datos["tipo"],
        productos=productos_sustancias,
        ecuacion_balanceada=datos["ecuacion"],
        nivel_peligro=datos["peligro"],
        explicacion=explicacion,
        sugerencia_seguridad=_sugerencia_por_peligro(datos["peligro"]),
        ejercicios=ejercicios,
    )


def _sugerencia_por_peligro(nivel: str) -> str:
    nivel = (nivel or "").lower()
    if nivel == "bajo":
        return "Usar gafas de seguridad y guantes es suficiente en un laboratorio escolar."
    if nivel == "medio":
        return "Debe realizarse bajo supervisión del profesor, con ventilación adecuada y equipo de protección."
    if nivel == "alto":
        return (
            "No debe realizarse en un laboratorio escolar. "
            "Solo personal especializado y en condiciones controladas."
        )
    return "Consultar siempre al profesor o a un profesional antes de mezclar sustancias."
