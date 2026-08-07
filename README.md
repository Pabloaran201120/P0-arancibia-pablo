# P0-arancibia-pablo

## Propósito general del proyecto

Implementar en Python puro una función de multiplicación de matrices (`mimatmul`),
medir su rendimiento (benchmark) para distintos tamaños de matrices y compararlo
con una implementación de referencia. También se recopila información básica del
computador (`src/system_info.py`) para documentar el ambiente donde corren las mediciones.

## Sistema operativo

Windows 11 (compilación 22631) — arquitectura 64 bits.

## Versión de Python

Python 3.13.15

## Ambiente virtual

Crear el ambiente virtual (desde la raíz del proyecto):

```powershell
python -m venv .venv
```

Activarlo en Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Desactivarlo:

```powershell
deactivate
```

## Instalar dependencias

Con el ambiente virtual activo:

```powershell
pip install -r requirements.txt
```

## Estructura del proyecto

```
src/system_info.py      # recopila info del computador
data/system_info.json    # salida de system_info.py
src/mimatmul.py          # función mimatmul(A, B)
tests/test_mimatmul.py   # pruebas de mimatmul
```

## Estado actual

El ambiente funciona, se obtuvo la información del computador y se inició la
implementación de `mimatmul`. La función ya multiplica matrices con dimensiones
compatibles y valida errores de dimensiones. El benchmark definitivo, el gráfico
y la documentación final se entregan en P0E2.
