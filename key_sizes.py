
import math
import numpy as np
import mceliece


def key_sizes(seed=0):
    G_pub, (S, G, P) = mceliece.keygen(np.random.default_rng(seed))

    n = P.shape[0]

    # Taille de la clé publique
    pub_bits = G_pub.size

    # Taille complète de la clé privée (S, G, P)
    priv_bits_full = S.size + G.size + P.size

    # Exemple : 4 x 7 = 28 bits
    # 16 + 28 + 49 = 93 bits

    # Taille compacte : S + représentation compacte de P
    # La permutation P est stockée en n indices,
    # avec ceil(log2(n)) bits par indice.
    priv_bits_compact = S.size + n * math.ceil(math.log2(n))

    return pub_bits, priv_bits_full, priv_bits_compact


if __name__ == "__main__":
    pub, full, compact = key_sizes()

    print(f"Clé publique : {pub} bits ({math.ceil(pub/8)} octets)")
    print(f"Clé privée (S, G, P) : {full} bits ({math.ceil(full/8)} octets)")
    print(f"Clé privée compacte : {compact} bits ({math.ceil(compact/8)} octets)")
