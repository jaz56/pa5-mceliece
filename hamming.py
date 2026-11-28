# hamming.py — Tâche 1 : code de Hamming (7,4) sur F2
import numpy as np

try:
    from gf2 import matmul2          # version de Nour (dès qu'elle est fusionnée)
except ImportError:
    def matmul2(A, B):               # version provisoire : produit matriciel modulo 2
        return (np.asarray(A, dtype=int) @ np.asarray(B, dtype=int)) % 2

# Paramètres du code
K, N = 4, 7                          # 4 bits de message, 7 bits de mot de code

# Partie qui calcule les 3 bits de contrôle
A = np.array([[1, 1, 0],
              [1, 0, 1],
              [0, 1, 1],
              [1, 1, 1]], dtype=np.uint8)

# Matrice génératrice G = [I4 | A]  (4 x 7)
G = np.concatenate([np.eye(K, dtype=np.uint8), A], axis=1)

# Matrice de contrôle H = [A^T | I3]  (3 x 7)
H = np.concatenate([A.T, np.eye(N - K, dtype=np.uint8)], axis=1)


def encode(m):
    """Encode un message de 4 bits en un mot de code de 7 bits : c = m . G (mod 2)."""
    return matmul2(m, G)


def syndrome(r):
    """Syndrome s = r . H^T (mod 2). Vaut 000 si r est un mot de code."""
    return matmul2(r, H.T)


def decode(r):
    """Corrige au plus 1 erreur.
    Renvoie (mot de code corrigé, message de 4 bits)."""
    r = np.array(r, dtype=np.uint8) % 2      # copie, pour ne pas modifier l'original
    s = syndrome(r)
    if s.any():                              # syndrome non nul -> il y a une erreur
        for j in range(N):
            if np.array_equal(H[:, j], s):   # la colonne j de H = syndrome -> erreur en j
                r[j] ^= 1                    # on inverse ce bit (XOR avec 1)
                break
    return r, r[:K]                          # code systématique : 4 premiers bits = message