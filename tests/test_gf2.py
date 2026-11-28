import sys
sys.path.insert(0, ".")

import numpy as np
from gf2 import *

rng = np.random.default_rng(1)

S = random_invertible(4, rng)
assert (matmul2(S, inv2(S)) == np.eye(4)).all()      # S . S^-1 = I

P = random_permutation(7, rng)
assert (matmul2(P, P.T) == np.eye(7)).all()          # P^-1 = P^T

assert hamming_weight(random_error(7, 2, rng)) == 2

print("gf2 OK")