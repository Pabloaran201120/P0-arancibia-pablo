def mimatmul(A, B):
    n = len(A)
    k = len(A[0]) if n else 0
    m = len(B[0]) if B else 0

    if not isinstance(A, list) or not isinstance(B, list):
        raise ValueError("A y B deben ser listas de listas")
    if n == 0 or k == 0 or len(B) == 0 or m == 0:
        raise ValueError("las matrices no pueden estar vacias")

    for fila in A:
        if not isinstance(fila, list) or len(fila) != k:
            raise ValueError("A debe ser una matriz rectangular")
    for fila in B:
        if not isinstance(fila, list) or len(fila) != m:
            raise ValueError("B debe ser una matriz rectangular")

    if k != len(B):
        raise ValueError(
            "dimensiones incompatibles: A es {}x{}, B es {}x{}".format(
                n, k, len(B), m
            )
        )

    C = [[0.0] * m for _ in range(n)]
    for i in range(n):
        for p in range(k):
            aip = A[i][p]
            for j in range(m):
                C[i][j] += aip * B[p][j]
    return C
