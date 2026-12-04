# qrng.py — générateur aléatoire quantique (QRNG) compatible avec mceliece.py
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


class QuantumRNG:
    """Remplace np.random.default_rng() : chaque bit vient de la mesure d'un qubit en superposition."""

    def __init__(self, backend=None):
        self.backend = backend or AerSimulator()   # simulateur ; un vrai QPU IBM pour du vrai hasard

    def bits(self, n):
        """n bits aléatoires : H sur n qubits puis mesure (chaque bit vaut 0 ou 1 avec proba 1/2)."""
        qc = QuantumCircuit(n, n)
        qc.h(range(n))
        qc.measure(range(n), range(n))
        mesure = self.backend.run(qc, shots=1, memory=True).result().get_memory()[0]
        return np.array([int(b) for b in mesure], dtype=np.uint8)

    def randint(self, upper):
        """Entier uniforme dans [0, upper) : on tire k bits et on rejette les valeurs trop grandes."""
        k = max(1, (upper - 1).bit_length())
        while True:
            v = int("".join(map(str, self.bits(k))), 2)
            if v < upper:
                return v

    # --- les 3 méthodes de numpy utilisées par gf2.py ---
    def integers(self, low, high, size=None, dtype=np.uint8):
        shape = size if size is not None else ()
        count = int(np.prod(shape)) if shape != () else 1
        if (low, high) == (0, 2):
            vals = self.bits(count)
        else:
            vals = np.array([low + self.randint(high - low) for _ in range(count)])
        return vals.astype(dtype).reshape(shape) if shape != () else dtype(vals[0])

    def permutation(self, n):
        """Mélange de Fisher-Yates avec des entiers quantiques."""
        p = list(range(n))
        for i in range(n - 1, 0, -1):
            j = self.randint(i + 1)
            p[i], p[j] = p[j], p[i]
        return np.array(p)

    def choice(self, n, size, replace=False):
        return self.permutation(n)[:size]
