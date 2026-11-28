# mceliece.py — Tâches 2 et 3 : McEliece simplifié avec Hamming (7,4)
import numpy as np
import hamming

try:
    from gf2 import matmul2, inv2, random_invertible, random_permutation, random_error
except ImportError:  # tant que gf2.py de Nour n'est pas fusionné
    from gf2_provisoire import matmul2, inv2, random_invertible, random_permutation, random_error


def keygen(rng):
    """Tâche 2 : génère la paire de clés.
    Renvoie (G_pub, (S, G, P)) = (clé publique, clé privée)."""
    S = random_invertible(hamming.K, rng)        # 4x4 inversible : brouille le message
    P = random_permutation(hamming.N, rng)       # 7x7 permutation : mélange les positions
    G_pub = matmul2(matmul2(S, hamming.G), P)    # clé publique : S . G . P
    return G_pub, (S, hamming.G, P)

def encrypt(m, G_pub, t, rng):
    """Tâche 3 : chiffre m avec la clé publique : c = m . G_pub + e, avec wt(e) = t."""
    e = random_error(G_pub.shape[1], t, rng)     # t erreurs à des positions aléatoires
    return (matmul2(m, G_pub) + e) % 2


def decrypt(c, private_key):
    """Tâche 3 : déchiffre c avec la clé privée (S, G, P)."""
    S, G, P = private_key
    c1 = matmul2(c, P.T)                         # ① annule P   (P^-1 = P^T)
    _, mS = hamming.decode(c1)                   # ② corrige l'erreur -> m.S
    return matmul2(mS, inv2(S))                  # ③ annule S   -> m