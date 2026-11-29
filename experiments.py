import numpy as np
import matplotlib
matplotlib.use("Agg")  # sauvegarde directe, sans fenetre
import matplotlib.pyplot as plt

import mceliece


def run_experiments(t_values=range(0, 5), trials=1000, seed=2026):
    rng = np.random.default_rng(seed)

    # Generation des cles
    G_pub, private_key = mceliece.keygen(rng)

    results = {}

    for t in t_values:
        ok = 0
        for _ in range(trials):
            m = rng.integers(0, 2, size=4, dtype=np.uint8)
            c = mceliece.encrypt(m, G_pub, t, rng)
            decrypted_message = mceliece.decrypt(c, private_key)
            if np.array_equal(decrypted_message, m):
                ok += 1
        results[t] = ok / trials

    return results


def run_multi_seeds(seeds=(1, 2, 3, 4, 5), **kwargs):
    """Bonus : meme experience avec plusieurs paires de cles."""
    return {s: run_experiments(seed=s, **kwargs) for s in seeds}


def plot_results(res, filename="taux_reussite.png"):
    plt.figure(figsize=(7, 4))
    plt.bar(list(res.keys()), [100 * r for r in res.values()])
    plt.xlabel("Nombre d'erreurs t")
    plt.ylabel("Messages retrouves (%)")
    plt.title("McEliece simplifie avec Hamming (7,4)")
    plt.ylim(0, 105)
    plt.xticks(list(res.keys()))
    plt.savefig(filename, dpi=150, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    res = run_experiments()
    for t, rate in res.items():
        print(f"t = {t} erreur(s) : {rate:.1%} de messages retrouves")
    plot_results(res)
    print("Graphique enregistre : taux_reussite.png")

    print("\nBonus : plusieurs graines (plusieurs paires de cles)")
    for s, r in run_multi_seeds().items():
        print(f"graine {s} :", {t: f"{v:.0%}" for t, v in r.items()})