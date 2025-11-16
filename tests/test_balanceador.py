from chemilab.balanceador import balancear_ecuacion, balancear_desde_lados


def test_balanceo_agua():
    ecuacion = "H2 + O2 -> H2O"
    balanceada = balancear_ecuacion(ecuacion)
    assert balanceada.replace(" ", "") in [
        "2H2+O2->2H2O",
        "2H2+1O2->2H2O",
    ]


def test_balanceo_combustion_metano():
    ecuacion = "CH4 + O2 -> CO2 + H2O"
    balanceada = balancear_ecuacion(ecuacion)
    # Ordenamos sin espacios para comparar más fácil
    s = balanceada.replace(" ", "")
    assert s in [
        "CH4+2O2->CO2+2H2O",
        "1CH4+2O2->1CO2+2H2O",
    ]


def test_balanceo_oxido_hierro():
    ecuacion = "Fe + O2 -> Fe2O3"
    balanceada = balancear_ecuacion(ecuacion)
    s = balanceada.replace(" ", "")
    assert s in [
        "4Fe+3O2->2Fe2O3",
        "4Fe+3O2->2Fe2O3",
    ]


def test_balancear_desde_lados():
    reactivos = ["H2", "O2"]
    productos = ["H2O"]
    coefs_react, coefs_prod = balancear_desde_lados(reactivos, productos)
    assert coefs_react == [2, 1]
    assert coefs_prod == [2]