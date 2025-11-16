from fractions import Fraction
from math import gcd
from typing import Dict, List, Tuple, Set


class EcuacionInvalidaError(Exception):
    pass


# -----------------------------
# PARTE 1: PARSER DE FÓRMULAS
# -----------------------------

def _es_mayus(c: str) -> bool:
    return "A" <= c <= "Z"


def _es_minus(c: str) -> bool:
    return "a" <= c <= "z"


def _es_num(c: str) -> bool:
    return "0" <= c <= "9"


def parsear_formula(formula: str) -> Dict[str, int]:
    """
    Convierte una fórmula como 'Fe2(SO4)3' en un diccionario:
    {'Fe': 2, 'S': 3, 'O': 12}
    Versión simplificada pero suficiente para la mayoría de ecuaciones escolares.
    """
    formula = formula.strip()
    if not formula:
        raise ValueError("Fórmula vacía")

    pila: List[Dict[str, int]] = [{}]
    i = 0
    n = len(formula)

    while i < n:
        c = formula[i]

        if c == "(":
            pila.append({})
            i += 1

        elif c == ")":
            i += 1
            # leer el número que viene después
            inicio = i
            while i < n and _es_num(formula[i]):
                i += 1
            mult = int(formula[inicio:i] or "1")
            grupo = pila.pop()
            for elem, cant in grupo.items():
                pila[-1][elem] = pila[-1].get(elem, 0) + cant * mult

        elif _es_mayus(c):
            # Inicio de un símbolo de elemento
            inicio = i
            i += 1
            while i < n and _es_minus(formula[i]):
                i += 1
            simbolo = formula[inicio:i]

            # leer subíndice numérico
            inicio_num = i
            while i < n and _es_num(formula[i]):
                i += 1
            cant = int(formula[inicio_num:i] or "1")

            pila[-1][simbolo] = pila[-1].get(simbolo, 0) + cant

        elif c in "+· ":
            # ignorar estos caracteres dentro de una fórmula
            i += 1
        else:
            raise ValueError(f"Carácter no esperado en fórmula: '{c}'")

    if len(pila) != 1:
        raise ValueError("Paréntesis desbalanceados en fórmula")

    return pila[0]


# -----------------------------------
# PARTE 2: PARSER DE ECUACIÓN COMPLETA
# -----------------------------------

def _separar_lados(ecuacion: str) -> Tuple[List[str], List[str]]:
    """
    Separa una ecuación del estilo 'Fe + O2 -> Fe2O3'
    en listas de fórmulas de reactivos y productos.
    Acepta '->' o '→'.
    """
    if "->" in ecuacion:
        izq, der = ecuacion.split("->")
    elif "→" in ecuacion:
        izq, der = ecuacion.split("→")
    else:
        raise EcuacionInvalidaError("La ecuación debe contener '->' o '→'.")

    reactivos = [r.strip() for r in izq.split("+") if r.strip()]
    productos = [p.strip() for p in der.split("+") if p.strip()]

    if not reactivos or not productos:
        raise EcuacionInvalidaError("Debe haber al menos un reactivo y un producto.")

    return reactivos, productos


# -----------------------------------
# PARTE 3: MATRIZ ESTEQUIOMÉTRICA
# -----------------------------------

def _construir_matriz(reactivos: List[str], productos: List[str]) -> Tuple[List[List[Fraction]], List[str]]:
    """
    Construye la matriz A para el sistema A x = 0.
    Filas = elementos, columnas = compuestos (reactivos + productos).
    Reactivos con signo +, productos con signo -.
    """
    compuestos = reactivos + productos
    num_react = len(reactivos)

    # obtener conjunto de todos los elementos
    elementos: Set[str] = set()
    descompuestos: List[Dict[str, int]] = []
    for f in compuestos:
        des = parsear_formula(f)
        descompuestos.append(des)
        elementos.update(des.keys())

    elementos_ordenados = sorted(elementos)
    filas: List[List[Fraction]] = []

    for elem in elementos_ordenados:
        fila: List[Fraction] = []
        # reactivos con signo positivo
        for j in range(num_react):
            cant = descompuestos[j].get(elem, 0)
            fila.append(Fraction(cant))
        # productos con signo negativo
        for j in range(num_react, len(compuestos)):
            cant = descompuestos[j].get(elem, 0)
            fila.append(Fraction(-cant))
        filas.append(fila)

    return filas, compuestos


# -----------------------------------
# PARTE 4: ESPACIO NULO (NULLSPACE) 1D
# -----------------------------------

def _nullspace_1d(matriz: List[List[Fraction]]) -> List[Fraction]:
    """
    Calcula un vector no trivial del espacio nulo de la matriz (A x = 0),
    asumiendo que el nullspace es de dimensión 1 (caso típico en ecuaciones escolares).
    Implementación básica de eliminación gaussiana.
    """
    if not matriz:
        raise ValueError("Matriz vacía")

    m = len(matriz)       # filas
    n = len(matriz[0])    # columnas

    # Copia profunda de la matriz
    A = [fila[:] for fila in matriz]

    # Eliminación hacia adelante (forma escalonada)
    fila_pivote = 0
    pivotes = [-1] * m

    for col in range(n):
        # buscar fila con valor no cero en esta columna
        piv = None
        for r in range(fila_pivote, m):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue

        # intercambiar filas si es necesario
        if piv != fila_pivote:
            A[fila_pivote], A[piv] = A[piv], A[fila_pivote]

        # normalizar fila pivote
        factor = A[fila_pivote][col]
        A[fila_pivote] = [v / factor for v in A[fila_pivote]]
        pivotes[fila_pivote] = col

        # eliminar en filas de abajo
        for r in range(fila_pivote + 1, m):
            factor = A[r][col]
            if factor != 0:
                A[r] = [v_r - factor * v_p for v_r, v_p in zip(A[r], A[fila_pivote])]

        fila_pivote += 1
        if fila_pivote == m:
            break

    # Asumimos que hay al menos una variable libre
    # Tomamos la última variable como libre = 1
    x = [Fraction(0) for _ in range(n)]
    libre_col = None

    # elegir una columna que no sea pivote como libre
    columnas_con_pivote = {c for c in pivotes if c != -1}
    for c in range(n - 1, -1, -1):
        if c not in columnas_con_pivote:
            libre_col = c
            break

    if libre_col is None:
        # Caso raro: matriz de rango completo -> solo solución trivial
        # Esto no debería pasar con ecuaciones balanceables bien formadas
        raise ValueError("No se encontró variable libre para el espacio nulo.")

    x[libre_col] = Fraction(1)

    # resolver hacia atrás para las variables pivote
    for i in range(m - 1, -1, -1):
        col_piv = pivotes[i]
        if col_piv == -1:
            continue
        suma = Fraction(0)
        for c in range(col_piv + 1, n):
            suma += A[i][c] * x[c]
        x[col_piv] = -suma  # porque la fila está normalizada

    return x


# -----------------------------------
# PARTE 5: ESCALAR A ENTEROS POSITIVOS
# -----------------------------------

def _escalar_a_enteros(coefs: List[Fraction]) -> List[int]:
    """
    Convierte una lista de Fraction a enteros mínimos positivos.
    """
    # denominadores
    dens = [f.denominator for f in coefs]
    # mcm de denominadores
    mcm = 1
    for d in dens:
        mcm = mcm * d // gcd(mcm, d)

    enteros = [int(f * mcm) for f in coefs]

    # si todos son negativos, multiplicamos por -1
    if all(c <= 0 for c in enteros):
        enteros = [-c for c in enteros]

    # simplificar por el mcd
    g = 0
    for c in enteros:
        g = gcd(g, abs(c))
    if g > 1:
        enteros = [c // g for c in enteros]

    return enteros


# -----------------------------------
# PARTE 6: FUNCIÓN PÚBLICA
# -----------------------------------

def balancear_ecuacion(ecuacion: str) -> str:
    """
    Recibe una ecuación tipo 'Fe + O2 -> Fe2O3' y devuelve
    la versión balanceada como string.
    """
    reactivos, productos = _separar_lados(ecuacion)
    matriz, compuestos = _construir_matriz(reactivos, productos)
    coefs_frac = _nullspace_1d(matriz)
    coefs = _escalar_a_enteros(coefs_frac)

    # separar coeficientes de reactivos y productos
    n_react = len(reactivos)
    coefs_react = coefs[:n_react]
    coefs_prod = coefs[n_react:]

    def _lado_str(compuestos: List[str], coefs: List[int]) -> str:
        partes = []
        for c, f in zip(coefs, compuestos):
            if c == 1:
                partes.append(f"{f}")
            else:
                partes.append(f"{c} {f}")
        return " + ".join(partes)

    lado_izq = _lado_str(reactivos, coefs_react)
    lado_der = _lado_str(productos, coefs_prod)

    return f"{lado_izq} -> {lado_der}"


# Función auxiliar si quieres usarlo desde otros módulos
def balancear_desde_lados(reactivos: List[str], productos: List[str]) -> Tuple[List[int], List[int]]:
    matriz, compuestos = _construir_matriz(reactivos, productos)
    coefs_frac = _nullspace_1d(matriz)
    coefs = _escalar_a_enteros(coefs_frac)
    n_react = len(reactivos)
    return coefs[:n_react], coefs[n_react:]