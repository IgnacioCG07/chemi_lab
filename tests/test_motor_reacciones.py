from chemilab.motor_reacciones import simular_reaccion


def test_reaccion_hcl_naoh():
    result = simular_reaccion(["HCl", "NaOH"])
    assert result.reaccion_ocurre is True
    assert "Ácido" in (result.tipo_reaccion or "")
    assert result.nivel_peligro == "Bajo"
    assert result.ecuacion_balanceada is not None
    assert "NaCl" in (result.ecuacion_balanceada or "")


def test_reaccion_no_registrada():
    result = simular_reaccion(["NaCl", "H2O"])
    assert result.reaccion_ocurre is False
    assert result.nivel_peligro in ["Desconocido", None]
    assert "no se registra una reacción típica" in (result.explicacion or "")