def shift_rows(state):
    """
    Effectue un décalage circulaire vers la gauche sur les lignes de la matrice.
    - Ligne 0 : pas de décalage
    - Ligne 1 : décalage d'1 cran vers la gauche
    - Ligne 2 : décalage de 2 crans
    - Ligne 3 : décalage de 3 crans
    """
    for i in range(1, 4):
        state[i] = state[i][i:] + state[i][:i]
    return state

if __name__ == "__main__":
    print("=== Test du module shift_rows ===")
    matrice_test = [
        [0, 1, 2, 3],
        [0, 1, 2, 3],
        [0, 1, 2, 3],
        [0, 1, 2, 3]
    ]
    print("Avant ShiftRows :")
    for ligne in matrice_test: print(ligne)
    
    shift_rows(matrice_test)
    print("\nAprès ShiftRows :")
    for ligne in matrice_test: print(ligne)