# tests/test_integration.py — vérifie que gf2 + hamming + mceliece fonctionnent ensemble
import itertools
import numpy as np
import hamming, mceliece
from gf2 import matmul2

rng = np.random.default_rng(0)

assert not matmul2(hamming.G, hamming.H.T).any()          # Tâche 1 : G.H^T = 0
G_pub, priv = mceliece.keygen(rng)
assert G_pub.shape == (4, 7)                               # Tâche 2 : dimensions conservées
for x in itertools.product([0, 1], repeat=4):              # Tâche 3 : les 16 messages
    m = np.array(x, dtype=np.uint8)
    for t in (0, 1):
        assert np.array_equal(mceliece.decrypt(mceliece.encrypt(m, G_pub, t, rng), priv), m)

print("Integration OK")