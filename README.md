# P0-arancibia-pablo

## Propósito del proyecto

Implementar en Python puro una función de multiplicación de matrices
(`mimatmul`), probarla, medir su rendimiento (benchmark) y compararla contra
NumPy (`A @ B`). También se recopila información del computador para
documentar el ambiente en que se realizaron las mediciones.

## Características del computador

Datos obtenidos ejecutando `src/system_info.py` (ver `data/system_info.json`):

| Característica | Valor |
|---|---|
| Sistema operativo | Windows 11 (build 22631), 64 bits |
| Procesador | AMD Athlon Silver 3050U with Radeon Graphics |
| Núcleos físicos / lógicos | 2 / 2 |
| RAM total | 3.42 GB |
| RAM disponible al medir | 0.34 GB |
| GPU | AMD Radeon(TM) Graphics (integrada) |
| Python | 3.13.15 |

## Estructura del proyecto

```
P0-arancibia-pablo/
├── README.md
├── AGENTS.md
├── requirements.txt
├── src/
│   ├── system_info.py      # recopila info del computador
│   ├── mimatmul.py         # función mimatmul(A, B) en Python puro
│   └── benchmark.py        # benchmark y generación de figura
├── tests/
│   └── test_mimatmul.py    # pruebas de mimatmul
├── data/
│   ├── system_info.json     # salida de system_info.py
│   └── benchmark_results.csv# mediciones del benchmark
└── figures/
    └── benchmark.png        # gráfico comparativo
```

## Ambiente reproducible

Comandos exactos para reproducir el proyecto desde cero:

```powershell
# 1. Clonar o descargar el repositorio
git clone https://github.com/Pabloaran201120/P0-arancibia-pablo.git
cd P0-arancibia-pablo

# 2. Crear el ambiente virtual
python -m venv .venv

# 3. Activarlo (Windows / PowerShell)
.\.venv\Scripts\Activate.ps1

# 4. Instalar las dependencias
pip install -r requirements.txt

# 5. Ejecutar las pruebas
python -m pytest tests

# 6. Ejecutar el benchmark (genera data/benchmark_results.csv y figures/benchmark.png)
python src/benchmark.py
```

Dependencias (en `requirements.txt`): `numpy`, `matplotlib`, `pytest`,
fijadas a las versiones con las que se generaron los datos.

## Información del computador

`src/system_info.py` genera `data/system_info.json` con sistema operativo,
arquitectura, versión de Python, procesador, núcleos, RAM total/disponible y
GPU. Se regenera con:

```powershell
python src/system_info.py
```

## Implementación de `mimatmul`

`src/mimatmul.py` implementa la multiplicación con ciclos explícitos de Python
(orden `i-p-j`), valida que las entradas sean listas rectangulares y produce
un error comprensible cuando las dimensiones son incompatibles. Funciona con
matrices cuadradas y rectangulares, y sus resultados coinciden con NumPy.
No utiliza internamente `@`, `np.matmul`, `np.dot` ni `np.einsum`.

## Pruebas

`tests/test_mimatmul.py` cubre: un caso conocido, matrices cuadradas,
matrices rectangulares, comparación contra NumPy y dimensiones
incompatibles. Todas se ejecutan con `pytest` (6 pruebas, todas pasan).

## Benchmark

`src/benchmark.py` compara `mimatmul` contra `numpy` (`A @ B`) usando:

- matrices `float64` aleatorias (cuadradas de tamaño 32, 64, 128 y 256);
- 3 repeticiones por tamaño y método;
- una ejecución de calentamiento por tamaño (no se mide);
- `time.perf_counter()` como reloj;
- tamaños seguros para este computador (2 núcleos, 3.42 GB de RAM);
- guardado de cada repetición en `data/benchmark_results.csv`.

Resultados (promedio de 3 repeticiones):

| Tamaño (n x n) | mimatmul (s) | numpy (s) |
|---|---|---|
| 32   | 0.027 | 0.000047 |
| 64   | 0.062 | 0.000092 |
| 128  | 0.636 | 0.012 |
| 256  | 6.525 | 0.0084 |

## Gráfico

`figures/benchmark.png` muestra el tamaño de matriz en el eje horizontal y el
tiempo de ejecución en el vertical, con los resultados de `mimatmul` y de
NumPy identificados claramente (escala log-log, con los puntos de cada
repetición).

## Observaciones de rendimiento

**¿`mimatmul` parece utilizar uno o varios núcleos?**
Uno. `mimatmul` es Python puro y, por el GIL, cada ejecución usa un único
núcleo. En este equipo (2 núcleos) no se observó uso simultáneo de ambos.

**¿NumPy parece utilizar uno o varios núcleos?**
NumPy delega la multiplicación en BLAS optimizado (código C/Fortran), que
puede usar varios hilos. El efecto principal observado no es el uso de varios
núcleos, sino el orden de magnitud de la aceleración: en `n = 256`,
`mimatmul` tardó ~6.5 s y NumPy ~0.008 s (más de 700 veces más rápido).

**¿Por qué NumPy es más rápido?**
Porque sus bucles están escritos en C/Fortran y compilados, aprovechan SIMD
del procesador y acceden a memoria de forma amigable con la caché. En cambio,
`mimatmul` interpreta bytecode de Python en cada iteración y manipula objetos
`float` de Python, lo que tiene un costo enorme por operación.

**¿Por qué las repeticiones no entregan exactamente el mismo tiempo?**
Por el ruido del sistema: planificación del sistema operativo, procesos en
segundo plano, cambios de frecuencia del CPU, temperatura y estado de las
cachés. Por ejemplo, en `n = 256` `mimatmul` varió entre 5.15 s y 8.58 s.

**¿Cuál es aproximadamente la matriz cuadrada de mayor tamaño que cabría en
la RAM libre del computador?**
Con ~0.34 GB de RAM disponible al momento de medir, usando NumPy `float64`
(3 matrices de `8·n²` bytes) cabría una matriz de n ≈ 3800; con listas de
Python (`~36` bytes por elemento) n ≈ 1800. Es una cota superior teórica
(ocuparía toda la RAM libre); en la práctica convendría usar tamaños menores.

## Uso de OpenCode

- **¿Qué parte realizó correctamente el agente?** Implementó y completó
  `mimatmul`, agregó la prueba de comparación con NumPy, desarrolló
  `benchmark.py` (calentamiento, repeticiones, CSV y gráfico), eligió tamaños
  seguros midiendo el rendimiento real, agregó GPU y RAM disponible a
  `system_info.py`, y escribió este README.
- **¿Qué parte tuvo que corregir o modificar?** La primera versión de la
  prueba con NumPy usaba `pytest.approx` sobre listas anidadas, que falló, y
  se corrigió usando `np.allclose`. También se ajustó el tamaño máximo del
  benchmark tras observar que `n = 320` tardaba ~10 s por corrida.
- **¿Qué archivo comprende mejor después del proyecto?** `mimatmul.py`: es
  corto y el orden de los ciclos (`i-p-j`) muestra por qué una buena
  localidad de los accesos a memoria importa.
- **¿Qué parte del código todavía le resulta menos clara?** El primer tiempo
  de NumPy en `n = 128` fue 0.0356 s (más de 100 veces las otras
  repeticiones): probablemente es la inicialización de los hilos de BLAS en
  la primera llamada grande, pero el mecanismo interno de threading de BLAS
  sigue siendo poco transparente.

## Estado final

El proyecto está completo y verificado: las 6 pruebas pasan, el benchmark
genera los datos y el gráfico, y toda la información se documenta en este
README.
