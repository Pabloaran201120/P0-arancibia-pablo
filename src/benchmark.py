"""Benchmark de mimatmul contra NumPy (A @ B).

Genera:
- data/benchmark_results.csv  (una fila por medicion)
- figures/benchmark.png       (grafico comparativo)
"""

import csv
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from mimatmul import mimatmul

RAIZ = Path(__file__).resolve().parent.parent

TAMANOS = [32, 64, 128, 256]
REPETICIONES = 3


def medir(func, a, b):
    inicio = time.perf_counter()
    func(a, b)
    return time.perf_counter() - inicio


def ejecutar_benchmark():
    resultados = []
    for n in TAMANOS:
        a_np = np.random.rand(n, n)
        b_np = np.random.rand(n, n)
        a_py = a_np.tolist()
        b_py = b_np.tolist()

        # Ejecucion de calentamiento (no se mide)
        mimatmul(a_py, b_py)
        a_np @ b_np

        for rep in range(1, REPETICIONES + 1):
            t_mi = medir(mimatmul, a_py, b_py)
            resultados.append(["mimatmul", n, rep, round(t_mi, 9)])
            t_np = medir(lambda x, y: x @ y, a_np, b_np)
            resultados.append(["numpy", n, rep, round(t_np, 9)])
    return resultados


def guardar_csv(resultados, ruta):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["metodo", "tamano", "repeticion", "tiempo_s"])
        writer.writerows(resultados)


def generar_grafico(resultados, ruta):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8, 6))
    for metodo, color in [("mimatmul", "tab:red"), ("numpy", "tab:blue")]:
        xs, ys = [], []
        for n in TAMANOS:
            tiempos = [r[3] for r in resultados if r[0] == metodo and r[1] == n]
            xs.append(n)
            ys.append(sum(tiempos) / len(tiempos))
        plt.loglog(xs, ys, marker="o", color=color, label=metodo)
        # mediciones individuales (muestran la variabilidad entre repeticiones)
        for r in resultados:
            if r[0] == metodo:
                plt.loglog(
                    r[1],
                    r[3],
                    marker=".",
                    linestyle="None",
                    color=color,
                    alpha=0.4,
                )
    plt.xlabel("Tamaño de la matriz (n x n)")
    plt.ylabel("Tiempo de ejecución (s)")
    plt.title("Comparación de rendimiento: mimatmul vs NumPy")
    plt.grid(True, which="both", linestyle="--", alpha=0.5)
    plt.legend(title="Método")
    plt.tight_layout()
    plt.savefig(ruta, dpi=150)


def main():
    resultados = ejecutar_benchmark()
    csv_path = RAIZ / "data" / "benchmark_results.csv"
    png_path = RAIZ / "figures" / "benchmark.png"
    guardar_csv(resultados, csv_path)
    generar_grafico(resultados, png_path)
    print("CSV guardado en:", csv_path)
    print("Grafico guardado en:", png_path)


if __name__ == "__main__":
    main()
