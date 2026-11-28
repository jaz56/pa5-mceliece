# gf2.py
import numpy as np


def matmul2(A, B):
    """Produit matriciel modulo 2."""
    return (np.asarray(A, dtype=int) @ np.asarray(B, dtype=int)) % 2


def inv2(M):
    """Inverse sur F2 par Gauss-Jordan sur [M | I]. Leve ValueError si non inversible."""
    M = np.asarray(M, dtype=np.uint8) % 2
    n = M.shape[0]
    A = np.concatenate([M, np.eye(n, dtype=np.uint8)], axis=1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if A[r, col] == 1), None)
        if pivot is None:
            raise ValueError("matrice non inversible sur F2")
        A[[col, pivot]] = A[[pivot, col]]
        for r in range(n):
            if r != col and A[r, col] == 1:
                A[r] ^= A[col]
    return A[:, n:]


def random_invertible(k, rng):
    """Tire des matrices k x k au hasard jusqu'a en trouver une inversible."""
    while True:
        S = rng.integers(0, 2, size=(k, k), dtype=np.uint8)
        try:
            inv2(S)
            return S
        except ValueError:
            pass


def random_permutation(n, rng):
    """Matrice identite n x n dont les lignes sont melangees."""
    return np.eye(n, dtype=np.uint8)[rng.permutation(n)]


def hamming_weight(v):
    """Nombre de 1 dans le vecteur."""
    return int(np.sum(v))


def random_error(n, t, rng):
    """Vecteur de n bits contenant exactement t uns a des positions aleatoires."""
    e = np.zeros(n, dtype=np.uint8)
    e[rng.choice(n, size=t, replace=False)] = 1
    return e