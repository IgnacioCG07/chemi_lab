import tkinter as tk
from tkinter import ttk, messagebox

from chemilab.balanceador import balancear_ecuacion
from chemilab.motor_reacciones import simular_reaccion, SUSTANCIAS_CONOCIDAS


def ejecutar_gui():
    root = tk.Tk()
    root.title("Chemi-Lab - Simulador Educativo de Química")

    # ----------------- FRAME PRINCIPAL -----------------
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    frame_balanceo = ttk.Frame(notebook)
    frame_simulacion = ttk.Frame(notebook)

    notebook.add(frame_balanceo, text="Balancear ecuación")
    notebook.add(frame_simulacion, text="Simular reacción")

    # ----------------- TAB: BALANCEO -----------------
    ttk.Label(frame_balanceo, text="Ingresa una ecuación química:").pack(anchor="w", pady=(10, 5))

    entry_ecuacion = ttk.Entry(frame_balanceo, width=60)
    entry_ecuacion.pack(anchor="w", pady=5)

    text_balanceo = tk.Text(frame_balanceo, width=70, height=10, wrap="word")
    text_balanceo.pack(pady=(10, 5))

    def accion_balancear():
        ecuacion = entry_ecuacion.get().strip()
        if not ecuacion:
            messagebox.showinfo("Chemi-Lab", "Por favor, ingresa una ecuación.")
            return
        try:
            balanceada = balancear_ecuacion(ecuacion)
            text_balanceo.delete("1.0", tk.END)
            text_balanceo.insert(tk.END, "Ecuación balanceada:\n")
            text_balanceo.insert(tk.END, balanceada + "\n")
        except Exception as e:
            text_balanceo.delete("1.0", tk.END)
            text_balanceo.insert(tk.END, "Error al balancear la ecuación:\n")
            text_balanceo.insert(tk.END, str(e))

    ttk.Button(frame_balanceo, text="Balancear", command=accion_balancear).pack(pady=5)

    # ----------------- TAB: SIMULACIÓN -----------------
    ttk.Label(frame_simulacion, text="Selecciona dos sustancias para mezclar:").pack(anchor="w", pady=(10, 5))

    sustancias_lista = sorted(SUSTANCIAS_CONOCIDAS.keys())

    combo1 = ttk.Combobox(frame_simulacion, values=sustancias_lista, state="readonly")
    combo2 = ttk.Combobox(frame_simulacion, values=sustancias_lista, state="readonly")
    combo1.pack(anchor="w", pady=2)
    combo2.pack(anchor="w", pady=2)

    text_simulacion = tk.Text(frame_simulacion, width=70, height=15, wrap="word")
    text_simulacion.pack(pady=(10, 5))

    def accion_simular():
        f1 = combo1.get().strip()
        f2 = combo2.get().strip()
        if not f1 or not f2:
            messagebox.showinfo("Chemi-Lab", "Selecciona dos sustancias.")
            return
        result = simular_reaccion([f1, f2])
        text_simulacion.delete("1.0", tk.END)

        if not result.reaccion_ocurre:
            text_simulacion.insert(tk.END, "No se registra una reacción típica entre estas sustancias.\n\n")
            if result.explicacion:
                text_simulacion.insert(tk.END, result.explicacion)
            return

        text_simulacion.insert(tk.END, f"Tipo de reacción: {result.tipo_reaccion}\n")
        text_simulacion.insert(tk.END, f"Nivel de peligro: {result.nivel_peligro}\n")
        if result.ecuacion_balanceada:
            text_simulacion.insert(tk.END, f"Ecuación balanceada: {result.ecuacion_balanceada}\n\n")

        if result.explicacion:
            text_simulacion.insert(tk.END, "Explicación:\n")
            text_simulacion.insert(tk.END, result.explicacion + "\n\n")

        if result.ejercicios:
            text_simulacion.insert(tk.END, "Ejercicios sugeridos:\n")
            for i, ej in enumerate(result.ejercicios, start=1):
                text_simulacion.insert(tk.END, f"\nPregunta {i}:\n")
                text_simulacion.insert(tk.END, ej["pregunta"] + "\n")
                text_simulacion.insert(tk.END, ej["alternativas"] + "\n")

    ttk.Button(frame_simulacion, text="Simular reacción", command=accion_simular).pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    ejecutar_gui()