#  Implémentation de l'AES-128 en Python

Ce projet est une implémentation de l'algorithme de chiffrement **Advanced Encryption Standard (AES) en 128 bits**, réalisée en Python.

Il a été développé dans le cadre du cours de **Cryptographie** dispensé par Mme Thi Xuan Vu (Université de Lille, Printemps 2026)

##  Architecture du projet

Le code est modularisé pour refléter les étapes exactes de l'algorithme :

- `src/step0_utils.py` : Utilitaires (XOR, conversion octets/matrice).
- `src/step1_sub_bytes.py` : Couche de confusion (S-Box).
- `src/step2_shift_rows.py` : 1ère couche de diffusion (Permutation circulaire).
- `src/step3_mix_columns.py` : 2ème couche de diffusion (Polynômes dans $GF(2^8)$).
- `src/step4_key_expansion.py` : Key Schedule (Génération des 11 clés de tour).
- `src/step5_add_round_key.py` : Injection de la clé.
- `src/main.py` : Orchestration des 10 tours (Rounds) de l'AES-128.

##  Comment lancer le projet

Ce projet utilise [uv](https://github.com/astral-sh/uv) pour la gestion de l'environnement, mais fonctionne avec n'importe quelle installation Python standard.

### Lancer l'algorithme principal
Exécute le chiffrement sur le cas d'usage de l'Exercice 12 du cours (Plaintext: *"Two One Nine Two"* / Key: *"Thats my Kung Fu"*).
```bash
make run