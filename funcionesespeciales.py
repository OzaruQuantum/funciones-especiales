import numpy as np
import matplotlib.pyplot as plt
from scipy.special import hermite, laguerre, legendre, jn
import itertools
import tkinter as tk
from tkinter import ttk

def graficar_polinomios(tipo, grados, x_min, x_max, num_puntos):
    x = np.linspace(x_min, x_max, num_puntos)
    line_styles = itertools.cycle(['-', '--', '-.', ':'])
    colors = itertools.cycle(['b', 'g', 'r', 'c', 'm', 'y', 'k'])
    
    for n in grados:
        if tipo == "Hermite":
            y = hermite(n)(x)
        elif tipo == "Laguerre":
            y = laguerre(n)(x)
        elif tipo == "Legendre":
            y = legendre(n)(x)
        elif tipo == "Bessel":
            y = jn(n, x)
        else:
            print("Tipo de polinomio no válido")
            return
        
        plt.plot(x, y, linestyle=next(line_styles), color=next(colors), label=f'{tipo} de orden {n}')
    
    plt.title(f"Polinomios de {tipo}")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)
    plt.axhline(0, color='black', lw=0.5)
    plt.axvline(0, color='black', lw=0.5)
    plt.legend()
    plt.show()

class Aplicacion:
    def __init__(self, root):
        self.root = root
        self.root.title("Graficador de Polinomios y Funciones de Bessel")

        # Tipo de polinomio o función de Bessel
        self.tipo_label = ttk.Label(root, text="Seleccione el tipo de polinomio o función de Bessel:")
        self.tipo_label.grid(column=0, row=0, padx=10, pady=10)
        
        self.tipo_var = tk.StringVar(value="Hermite")
        self.tipo_combobox = ttk.Combobox(root, textvariable=self.tipo_var, values=["Hermite", "Laguerre", "Legendre", "Bessel"])
        self.tipo_combobox.grid(column=1, row=0, padx=10, pady=10)

        # Número de polinomios o funciones de Bessel
        self.num_polinomios_label = ttk.Label(root, text="Número de polinomios o funciones de Bessel:")
        self.num_polinomios_label.grid(column=0, row=1, padx=10, pady=10)

        self.num_polinomios_entry = ttk.Entry(root)
        self.num_polinomios_entry.grid(column=1, row=1, padx=10, pady=10)

        # Grados de los polinomios o funciones de Bessel
        self.grados_label = ttk.Label(root, text="Ingrese los grados separados por comas:")
        self.grados_label.grid(column=0, row=2, padx=10, pady=10)

        self.grados_entry = ttk.Entry(root)
        self.grados_entry.grid(column=1, row=2, padx=10, pady=10)

        # Rango de x
        self.x_min_label = ttk.Label(root, text="Límite inferior del rango de x:")
        self.x_min_label.grid(column=0, row=3, padx=10, pady=10)

        self.x_min_entry = ttk.Entry(root)
        self.x_min_entry.grid(column=1, row=3, padx=10, pady=10)

        self.x_max_label = ttk.Label(root, text="Límite superior del rango de x:")
        self.x_max_label.grid(column=0, row=4, padx=10, pady=10)

        self.x_max_entry = ttk.Entry(root)
        self.x_max_entry.grid(column=1, row=4, padx=10, pady=10)

        # Número de puntos para graficar
        self.num_puntos_label = ttk.Label(root, text="Número de puntos para graficar:")
        self.num_puntos_label.grid(column=0, row=5, padx=10, pady=10)

        self.num_puntos_entry = ttk.Entry(root)
        self.num_puntos_entry.grid(column=1, row=5, padx=10, pady=10)

        # Botón para generar la gráfica
        self.graficar_button = ttk.Button(root, text="Generar gráfica", command=self.generar_grafica)
        self.graficar_button.grid(column=0, row=6, columnspan=2, pady=20)

    def generar_grafica(self):
        tipo = self.tipo_var.get()
        try:
            num_polinomios = int(self.num_polinomios_entry.get())
            grados = list(map(int, self.grados_entry.get().split(',')))
            x_min = float(self.x_min_entry.get())
            x_max = float(self.x_max_entry.get())
            num_puntos = int(self.num_puntos_entry.get())
            
            if len(grados) != num_polinomios:
                raise ValueError("El número de grados no coincide con el número de polinomios o funciones de Bessel")
            
            graficar_polinomios(tipo, grados, x_min, x_max, num_puntos)
        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = Aplicacion(root)
    root.mainloop()
