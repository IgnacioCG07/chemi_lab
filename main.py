# main.py

import chemilab.motor_reacciones as motor_reacciones
from chemilab.balanceador import balancear_ecuacion
from chemilab.profesor import generar_guia_ejercicios


def mostrar_menu_principal():
    print("=" * 60)
    print("      CHEMI-LAB: Simulador Educativo de Química")
    print("=" * 60)
    modo = "UNIVERSITARIO" if motor_reacciones.MODO_AVANZADO else "ESCOLAR"
    print(f"   Modo actual: {modo}")
    print("=" * 60)
    print("1) Modo estudiante: probar una mezcla")
    print("2) Ver sustancias disponibles")
    print("3) Balancear una ecuación química")
    print("4) Modo profesor: generar guía de ejercicios")
    print("5) Abrir interfaz gráfica (Tkinter)")
    print("6) Cambiar modo Escolar / Universitario")
    print("0) Salir")
    print("=" * 60)


def pedir_reactivos() -> list:
    print("\nIngresa las fórmulas de las sustancias que quieres mezclar.")
    print("Ejemplos: HCl, NaOH, NaClO, CH3COOH, CH4, O2, H2O, CO2")
    print("Separa por coma. Ej: HCl, NaOH")
    entrada = input("Reactivos: ")
    formulas = [f.strip() for f in entrada.split(",") if f.strip()]
    return formulas


def mostrar_resultado_simulacion(result):
    print("\n=== RESULTADO DE LA SIMULACIÓN ===")

    if not result.reaccion_ocurre:
        print("Según Chemi-Lab, no se registra una reacción típica.\n")
        if result.explicacion:
            print(result.explicacion)
        return

    print(f"Tipo de reacción: {result.tipo_reaccion}")
    print(f"Nivel de peligro estimado: {result.nivel_peligro}")
    if result.ecuacion_balanceada:
        print(f"Ecuación (balanceada): {result.ecuacion_balanceada}")

    if result.productos:
        print("\nProductos formados:")
        for p in result.productos:
            print(f" - {p.etiqueta()}")

    if result.sugerencia_seguridad:
        print("\nRecomendación de seguridad:")
        print(result.sugerencia_seguridad)

    if result.explicacion:
        print("\nExplicación para estudiantes:")
        print(result.explicacion)

    if result.ejercicios:
        print("\nEjercicios sugeridos:")
        for i, ej in enumerate(result.ejercicios, start=1):
            print(f"\nPregunta {i}:")
            print(ej["pregunta"])
            print(ej["alternativas"])
            print(f"(Respuesta correcta: {ej['respuesta_correcta']})")


def mostrar_sustancias_disponibles():
    print("\nSustancias conocidas por Chemi-Lab:")
    for s in motor_reacciones.SUSTANCIAS_CONOCIDAS.values():
        print(f" - {s.etiqueta()}")


def menu_balancear_ecuacion():
    print("\n=== BALANCEO DE ECUACIONES QUÍMICAS ===")
    print("Ejemplos:")
    print("  H2 + O2 -> H2O")
    print("  CH4 + O2 -> CO2 + H2O")
    print("  Fe + O2 -> Fe2O3")
    ecuacion = input("\nIngresa la ecuación a balancear: ").strip()
    if not ecuacion:
        print("No ingresaste ninguna ecuación.")
        return

    try:
        balanceada = balancear_ecuacion(ecuacion)
        print("\nEcuación balanceada:")
        print(balanceada)
    except Exception as e:
        print("\nOcurrió un error al intentar balancear la ecuación:")
        print(str(e))
        print("Verifica que la ecuación esté bien escrita (paréntesis, elementos, '->').")


def menu_modo_profesor():
    print("\n=== MODO PROFESOR: GUIA DE EJERCICIOS ===")
    print("Esta opción generará una guía de ejercicios en un archivo de texto.")
    nombre_archivo = input("Nombre del archivo (ej: guia_quimica.txt): ").strip()
    if not nombre_archivo:
        nombre_archivo = "guia_quimica.txt"

    generar_guia_ejercicios(nombre_archivo)
    print(f"\nGuía generada correctamente en el archivo: {nombre_archivo}")
    print("Puedes abrirlo con Word o similar y luego guardarlo como PDF si quieres.")


def main():
    while True:
        mostrar_menu_principal()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            formulas = pedir_reactivos()
            result = motor_reacciones.simular_reaccion(formulas)
            mostrar_resultado_simulacion(result)
            input("\nPresiona ENTER para volver al menú...")

        elif opcion == "2":
            mostrar_sustancias_disponibles()
            input("\nPresiona ENTER para volver al menú...")

        elif opcion == "3":
            menu_balancear_ecuacion()
            input("\nPresiona ENTER para volver al menú...")

        elif opcion == "4":
            menu_modo_profesor()
            input("\nPresiona ENTER para volver al menú...")

        elif opcion == "5":
            from gui import ejecutar_gui
            ejecutar_gui()

        elif opcion == "6":
            # Cambiar modo escolar / universitario
            nuevo_modo = not motor_reacciones.MODO_AVANZADO
            motor_reacciones.actualizar_modo_avanzado(nuevo_modo)
            estado = "UNIVERSITARIO" if nuevo_modo else "ESCOLAR"
            print(f"\nModo cambiado: ahora Chemi-Lab está en modo {estado}.")
            input("\nPresiona ENTER para volver al menú...")

        elif opcion == "0":
            print("Gracias por usar Chemi-Lab. ¡Hasta luego!")
            break

        else:
            print("Opción no válida. Intenta nuevamente.\n")


if __name__ == "__main__":
    main()
