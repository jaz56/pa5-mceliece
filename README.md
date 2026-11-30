# pa5-mceliece
 
Programming Assignment 5 — Cryptographie post-quantique (Dr. Amor Gueddana, ENICarthage, 2026–2027)
**McEliece simplifié avec un code de Hamming (7,4)**
 
Binôme : Yassmine & Nour
 
## Contenu
 
| Fichier | Rôle | Auteur |
|---|---|---|
| `gf2.py` | outils de calcul sur F2 (produit, inverse, matrices aléatoires) | Nour |
| `hamming.py` | code de Hamming (7,4) : G, H, encodage, décodage par syndrome (tâche 1) | Yassmine |
| `mceliece.py` | génération des clés, chiffrement, déchiffrement (tâches 2 et 3) | Yassmine |
| `experiments.py` | taux de réussite selon le nombre d'erreurs + graphique (tâche 4) | Nour |
| `key_sizes.py` | tailles des clés (tâche 5) | Nour |
| `tests/` | tests unitaires et test d'intégration | Yassmine & Nour |
| `PA5_McEliece.ipynb` | notebook final : explications et résultats des 5 tâches | Yassmine & Nour |
 
## Installation
 
```
pip install numpy matplotlib jupyter
```
 
## Exécution
 
```
python -m tests.test_gf2
python -m tests.test_integration
jupyter notebook PA5_McEliece.ipynb
```
 
Dans Jupyter : **Kernel → Restart & Run All**.
 