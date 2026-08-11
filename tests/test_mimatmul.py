import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from mimatmul import mimatmul


def test_matriz_2x2():
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    esperado = [[19, 22], [43, 50]]
    assert mimatmul(A, B) == esperado


def test_matriz_identidad():
    A = [[1, 2, 3], [4, 5, 6]]
    I = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert mimatmul(A, I) == A


def test_matriz_rectangular():
    A = [[1, 2], [3, 4], [5, 6]]
    B = [[1, 0, 1], [0, 1, 0]]
    esperado = [[1, 2, 1], [3, 4, 3], [5, 6, 5]]
    assert mimatmul(A, B) == esperado


def test_dimensiones_incompatibles():
    A = [[1, 2, 3]]
    B = [[1, 2], [3, 4]]
    with pytest.raises(ValueError):
        mimatmul(A, B)


def test_entradas_vacias():
    with pytest.raises(ValueError):
        mimatmul([], [[1], [2]])
    with pytest.raises(ValueError):
        mimatmul([[1], [2]], [])


def test_resultados_consistentes_con_numpy():
    rng = np.random.default_rng(42)
    A = rng.random((3, 4))
    B = rng.random((4, 2))
    resultado = np.array(mimatmul(A.tolist(), B.tolist()))
    esperado = A @ B
    assert resultado.shape == esperado.shape
    assert np.allclose(resultado, esperado)

