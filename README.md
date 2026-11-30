# pa5-mceliece — McEliece simplifié avec un code de Hamming (7,4)

**Programming Assignment 5 — Cryptographie post-quantique**
Dr. Amor Gueddana — ENICarthage, 2026–2027
Binôme : **Yassmine** & **Nour**

Ce dépôt implémente en Python une version pédagogique du **cryptosystème de McEliece**, le premier système de chiffrement à clé publique fondé sur les **codes correcteurs d'erreurs** (1978). Le code de Hamming (7,4) sert à illustrer les principes : construction du code, masquage de sa structure dans une clé publique, chiffrement par ajout volontaire d'erreurs, et déchiffrement par correction de ces erreurs.

> ⚠️ Projet **pédagogique** : avec un code aussi petit, le système n'offre **aucune sécurité réelle**. Il illustre la **construction** de McEliece, pas sa **sécurité**.

---

## Sommaire

1. [L'idée en une phrase](#1-lidée-en-une-phrase)
2. [Comprendre l'algorithme](#2-comprendre-lalgorithme)
3. [Exemple complet pas à pas](#3-exemple-complet-pas-à-pas)
4. [Résultats](#4-résultats)
5. [Organisation du code](#5-organisation-du-code)
6. [Installation et exécution](#6-installation-et-exécution)
7. [Utiliser le module](#7-utiliser-le-module)
8. [Limites de ce projet](#8-limites-de-ce-projet)
9. [Répartition du travail](#9-répartition-du-travail)
10. [Références](#10-références)

---

## 1. L'idée en une phrase

On chiffre un message en l'encodant avec une matrice publique « déguisée », puis en **ajoutant volontairement des erreurs**. Seul le destinataire, qui connaît la structure cachée du code (un code de Hamming), sait corriger ces erreurs et retrouver le message.

La sécurité du vrai McEliece repose sur un problème difficile : **décoder un code linéaire qui paraît aléatoire**, en présence d'erreurs. Ce problème est NP-difficile dans le cas général, et aucun algorithme quantique connu (comme celui de Shor) ne le résout efficacement. C'est pour cela que McEliece est un candidat **post-quantique**.

---

## 2. Comprendre l'algorithme

Tous les calculs se font sur **F₂**, c'est-à-dire modulo 2 : `1 + 1 = 0`, et l'addition est un XOR.

### 2.1 Le code de Hamming (7,4) — tâche 1

Le code transforme un **message de k = 4 bits** en un **mot de code de n = 7 bits**, en ajoutant 3 bits de contrôle.

On utilise la forme **systématique** :

```math
G = [\,I_4 \mid A\,] \quad (4 \times 7), \qquad H = [\,A^T \mid I_3\,] \quad (3 \times 7), \qquad
A = \begin{pmatrix}1&1&0\\1&0&1\\0&1&1\\1&1&1\end{pmatrix}
```

| Opération | Formule | Rôle |
|---|---|---|
| Encodage | `c = m · G` | les 4 premiers bits de `c` recopient le message, les 3 derniers sont les bits de contrôle |
| Syndrome | `s = r · Hᵀ` | vaut `000` si `r` est un mot de code |
| Décodage | si `s ≠ 000`, `s` est égal à la **colonne j de H** → on inverse le bit j | corrige 1 erreur |

**Propriétés vérifiées dans le notebook :**

- `G · Hᵀ = 0` : tout mot de code a un syndrome nul ;
- 16 mots de code distincts (2⁴ messages) ;
- **distance minimale d = 3**, donc le code corrige ⌊(d − 1)/2⌋ = **1 erreur** ;
- les 7 × 16 = 112 erreurs simples possibles sont toutes corrigées.

Le Hamming (7,4) est un **code parfait** : les 16 boules de rayon 1 autour des mots de code contiennent chacune 8 mots, et 16 × 8 = 128 = 2⁷. Elles recouvrent donc tout l'espace sans se chevaucher.

### 2.2 Génération des clés — tâche 2

Publier `G` directement ne cacherait rien : on reconnaîtrait la forme `[I₄ | A]` d'un code de Hamming. McEliece publie donc une version **déguisée** :

```math
G_{pub} = S \cdot G \cdot P
```

| Matrice | Taille | Rôle | Statut |
|---|---|---|---|
| `S` | 4 × 4, **inversible** | mélange les lignes de `G` (changement de base, le code reste le même) | 🔒 privée |
| `G` (ou `H`) | 4 × 7 | structure du code, permet de décoder | 🔒 privée |
| `P` | 7 × 7, **permutation** | mélange les positions des bits ; `P⁻¹ = Pᵀ` | 🔒 privée |
| `G_pub` | 4 × 7 | clé publique, ressemble à une matrice quelconque | 🌐 publique |
| `t = 1` | — | nombre d'erreurs à ajouter | 🌐 publique |

- `S` doit être **inversible** pour pouvoir annuler son effet au déchiffrement. Elle est tirée au hasard jusqu'à obtenir une matrice inversible sur F₂.
- `P` est une **permutation** : elle déplace les bits sans en changer le nombre. Une erreur reste donc une seule erreur.
- Le masquage **conserve les dimensions** (4 × 7) et la **distance minimale** (3).

### 2.3 Chiffrement — tâche 3

L'émetteur ne connaît que `G_pub` :

```math
c = m \cdot G_{pub} + e \pmod 2, \qquad \text{avec } \mathrm{wt}(e) = t = 1
```

`e` est un vecteur de 7 bits contenant exactement `t` bits à 1, placés au hasard.

### 2.4 Déchiffrement — tâche 3

Le destinataire défait les couches **dans l'ordre inverse** :

```
       c  ──①  × Pᵀ  ──►  c·Pᵀ = (m·S)·G + e·Pᵀ
                              │
                         ②  décodage de Hamming (syndrome)
                              │
                              ▼
                             m·S  ──③  × S⁻¹  ──►  m
```

| Étape | Calcul | Pourquoi ça marche |
|---|---|---|
| ① Annuler `P` | `c · Pᵀ = (m·S)·G + e·Pᵀ` | `P·Pᵀ = I` ; `e·Pᵀ` contient toujours **une seule** erreur, déplacée |
| ② Corriger l'erreur | décodage par syndrome | le Hamming corrige 1 erreur ; les 4 premiers bits du mot corrigé valent `m·S` |
| ③ Annuler `S` | `(m·S) · S⁻¹ = m` | `S` est inversible |

---

## 3. Exemple complet pas à pas

Avec les clés générées par la graine `2026` (voir le notebook) :

```
S =                 P (échange les positions 2↔6 et 3↔4)      G_pub = S·G·P =
[[1 1 0 1]                                                    [[1 1 0 1 1 0 0]
 [0 1 1 0]                                                     [0 1 0 1 0 1 1]
 [1 0 1 0]                                                     [1 0 1 1 0 0 1]
 [0 0 1 1]]                                                    [0 0 0 1 1 0 1]]
```

| Étape | Valeur |
|---|---|
| Message `m` | `[1 0 1 1]` |
| `m · G_pub` | `[0 1 1 1 0 0 0]` |
| Erreur `e` | `[0 0 0 0 0 0 1]` (position 6) |
| **Chiffré `c`** | `[0 1 1 1 0 0 1]` |
| ① `c · Pᵀ` | `[0 1 1 0 1 0 1]` — l'erreur est passée en position 2 |
| Syndrome | `[0 1 1]` = colonne 2 de `H` |
| ② Mot corrigé | `[0 1 0 0 1 0 1]` → `m·S = [0 1 0 0]` |
| ③ `m·S · S⁻¹` | **`[1 0 1 1]`** ✓ message retrouvé |

---

## 4. Résultats

### 4.1 Taux de réussite selon le nombre d'erreurs — tâche 4

1000 messages aléatoires pour chaque valeur de `t`, répétés avec 5 paires de clés différentes :

| Nombre d'erreurs `t` | Messages retrouvés |
|:---:|:---:|
| 0 | 100 % |
| 1 | 100 % |
| 2 | 0 % |
| 3 | 0 % |
| 4 | 0 % |

![Taux de réussite](taux_reussite.png)

**Pourquoi ce passage brutal de 100 % à 0 % ?** Le code corrige exactement 1 erreur. Comme il est **parfait**, tout mot reçu est à distance ≤ 1 d'un unique mot de code. Avec 2 erreurs ou plus, ce mot de code n'est jamais le bon : le décodeur « corrige » vers un mauvais mot **sans détecter l'échec**. C'est pourquoi McEliece fixe `t` exactement à la capacité de correction du code.

### 4.2 Tailles de clés — tâche 5

| Système | Problème difficile | Niveau NIST | Clé publique | Clé privée | Chiffré |
|---|---|:---:|---:|---:|---:|
| **Notre McEliece simplifié** | décodage d'un code linéaire | aucun | 4 o (28 bits) | 12 o (93 bits) | 1 o |
| ML-KEM-512 (Kyber) | Module-LWE (réseaux) | 1 | 800 o | 1 632 o | 768 o |
| ML-KEM-768 | Module-LWE | 3 | 1 184 o | 2 400 o | 1 088 o |
| ML-KEM-1024 | Module-LWE | 5 | 1 568 o | 3 168 o | 1 568 o |
| Classic McEliece 348864 | codes de Goppa | 1 | 261 120 o | 6 492 o | 96 o |
| Classic McEliece 6688128 | codes de Goppa | 5 | 1 044 992 o | 13 932 o | 208 o |

**À retenir :**

- À sécurité égale (niveau 1), la clé publique de Classic McEliece est **environ 326 fois plus grande** que celle de ML-KEM, mais son chiffré est **8 fois plus petit**.
- McEliece repose sur les **codes correcteurs**, ML-KEM sur les **réseaux euclidiens**. Avoir deux familles indépendantes protège si l'une d'elles est cassée.
- McEliece (1978) résiste depuis près de **50 ans** d'analyse avec les codes de Goppa. Le NIST a standardisé ML-KEM (FIPS 203, 2024), puis retenu HQC (lui aussi à base de codes) en mars 2025 ; l'ISO a standardisé Classic McEliece en juin 2026.

---

## 5. Organisation du code

```
pa5-mceliece/
├── gf2.py               outils sur F2 : produit, inverse, matrices aléatoires, erreurs
├── hamming.py           tâche 1 : G, H, encode, syndrome, decode
├── mceliece.py          tâches 2 et 3 : keygen, encrypt, decrypt
├── experiments.py       tâche 4 : taux de réussite + graphique
├── key_sizes.py         tâche 5 : tailles des clés
├── tests/
│   ├── test_gf2.py          tests des outils F2
│   └── test_integration.py  vérifie que tous les modules fonctionnent ensemble
├── taux_reussite.png    graphique de la tâche 4
└── PA5_McEliece.ipynb   notebook final : explications et résultats des 5 tâches
```

Dépendances entre modules :

```
gf2.py  ──►  hamming.py  ──►  mceliece.py  ──►  experiments.py
                                    └────────►  key_sizes.py
```

Toutes les matrices et tous les vecteurs sont des tableaux NumPy `uint8` contenant des 0 et des 1.

| Module | Fonction | Entrée → sortie |
|---|---|---|
| `gf2` | `matmul2(A, B)` | produit matriciel modulo 2 |
| `gf2` | `inv2(M)` | inverse sur F₂ (Gauss-Jordan), `ValueError` si non inversible |
| `gf2` | `random_invertible(k, rng)` | matrice k × k inversible aléatoire |
| `gf2` | `random_permutation(n, rng)` | matrice de permutation n × n |
| `gf2` | `random_error(n, t, rng)` | vecteur de n bits avec exactement t uns |
| `hamming` | `encode(m)` | 4 bits → mot de code de 7 bits |
| `hamming` | `syndrome(r)` | 7 bits → syndrome de 3 bits |
| `hamming` | `decode(r)` | 7 bits → (mot corrigé, message de 4 bits) |
| `mceliece` | `keygen(rng)` | → `G_pub, (S, G, P)` |
| `mceliece` | `encrypt(m, G_pub, t, rng)` | → chiffré de 7 bits |
| `mceliece` | `decrypt(c, private_key)` | → message de 4 bits |
| `experiments` | `run_experiments()` | → `{t: taux de réussite}` |
| `key_sizes` | `key_sizes()` | → (bits clé publique, bits clé privée, bits clé privée compacte) |

---

## 6. Installation et exécution

**Prérequis :** Python 3.10 ou plus récent.

```bash
git clone https://github.com/jaz56/pa5-mceliece.git
cd pa5-mceliece
pip install numpy matplotlib jupyter
```

**Lancer les tests** (depuis le dossier du projet) :

```bash
python -m tests.test_gf2           # -> gf2 OK
python -m tests.test_integration   # -> Integration OK
```

**Lancer les scripts :**

```bash
python experiments.py    # taux de réussite pour t = 0..4 + taux_reussite.png
python key_sizes.py      # tailles des clés
```

**Ouvrir le notebook :**

```bash
jupyter notebook PA5_McEliece.ipynb
```

puis **Kernel → Restart & Run All**.

---

## 7. Utiliser le module

```python
import numpy as np
import mceliece

rng = np.random.default_rng(2026)                 # graine fixe = résultats reproductibles

G_pub, private_key = mceliece.keygen(rng)         # clé publique, clé privée (S, G, P)

m = np.array([1, 0, 1, 1], dtype=np.uint8)        # message de 4 bits
c = mceliece.encrypt(m, G_pub, t=1, rng=rng)      # chiffré de 7 bits (1 erreur ajoutée)
m_rec = mceliece.decrypt(c, private_key)          # message retrouvé

print(m, "->", c, "->", m_rec)
```

---

## 8. Limites de ce projet

- **Seulement 16 messages possibles :** un attaquant teste les 16 messages `m` et garde celui pour lequel `c − m·G_pub` a au plus un bit à 1.
- **La permutation ne cache presque rien :** il n'existe que 30 codes différents obtenus en permutant le Hamming (7,4) (7! / 168).
- **Code connu et public :** la structure du Hamming est déjà connue de tous.
- **Chiffrement direct d'un message :** les vrais schémas (Classic McEliece, ML-KEM) sont des **KEM** qui établissent une clé secrète partagée, avec hachage et protections supplémentaires.

Le vrai Classic McEliece utilise des **codes de Goppa** binaires avec `n = 3488` à `8192` et `t = 64` à `128` erreurs, ce qui rend le décodage sans clé privée hors de portée.

---

## 9. Répartition du travail

| | Yassmine | Nour |
|---|---|---|
| Code | `hamming.py`, `mceliece.py`, `tests/test_integration.py` | `gf2.py`, `experiments.py`, `key_sizes.py`, `tests/test_gf2.py` |
| Tâches | 1, 2, 3 | 4, 5 |
| Notebook | introduction, tâches 1 à 3, intégration finale | tâches 4 et 5, conclusion, références |

Workflow Git : une branche par partie, fusion dans `main` par Pull Request, et test d'intégration relancé après chaque fusion.

---

## 10. Références

1. R. J. McEliece, *A Public-Key Cryptosystem Based on Algebraic Coding Theory*, DSN Progress Report, 1978.
2. NIST, *FIPS 203 : Module-Lattice-Based Key-Encapsulation Mechanism Standard* (ML-KEM), 2024.
3. Classic McEliece, site officiel : https://classic.mceliece.org
4. Open Quantum Safe, *liboqs : algorithmes pris en charge* : https://openquantumsafe.org
5. IETF, *draft-josefsson-mceliece-05*, Classic McEliece (juin 2026).
6. ISO/IEC 18033-2:2006/Amd 2:2026, *Asymmetric ciphers, Amendment 2*.
7. NIST, *HQC Announced as a 4th Round Selection*, 11 mars 2025.
8. *A Survey on Code-Based Cryptography*, arXiv:2201.07119.
