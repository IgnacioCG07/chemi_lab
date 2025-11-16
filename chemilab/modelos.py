from dataclasses import dataclass
from typing import List, Optional, Dict


@dataclass
class Sustancia:
    """Representa una sustancia química simple."""
    formula: str
    nombre_comun: str
    estado: Optional[str] = None  # s, l, g, aq

    def etiqueta(self) -> str:
        """Texto amigable para mostrar a estudiantes."""
        if self.estado:
            return f"{self.formula} ({self.nombre_comun}, {self.estado})"
        return f"{self.formula} ({self.nombre_comun})"


@dataclass
class ResultadoSimulacion:
    """Resultado de una simulación en Chemi-Lab."""
    reaccion_ocurre: bool
    tipo_reaccion: Optional[str] = None
    productos: Optional[List[Sustancia]] = None
    ecuacion_balanceada: Optional[str] = None
    nivel_peligro: Optional[str] = None  # Bajo, Medio, Alto
    explicacion: Optional[str] = None
    sugerencia_seguridad: Optional[str] = None
    ejercicios: Optional[List[Dict[str, str]]] = None