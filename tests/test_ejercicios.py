from chemilab.ejercicios import generar_ejercicios_basicos


def test_generar_ejercicios_basicos():
    formulas = ["HCl", "NaOH"]
    datos_reaccion = {
        "tipo": "Ácido–base (neutralización)",
        "ecuacion": "HCl + NaOH -> NaCl + H2O",
        "productos": ["NaCl", "H2O"],
    }

    ejercicios = generar_ejercicios_basicos(formulas, datos_reaccion)

    assert len(ejercicios) >= 1
    assert "pregunta" in ejercicios[0]
    assert "alternativas" in ejercicios[0]
    assert ejercicios[0]["respuesta_correcta"] in ["a", "b", "c", "d"]