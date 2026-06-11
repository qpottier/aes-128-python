def add_round_key(state, round_key):
    """
    Effectue un XOR entre la matrice d'état et la clé de tour actuelle.
    La clé de tour est une liste de 4 mots (représentant les 4 colonnes).
    """
    for col in range(4):
        mot_cle = round_key[col]
        for row in range(4):
            state[row][col] = state[row][col] ^ mot_cle[row]
    return state

if __name__ == "__main__":
    print("=== Test du module add_round_key ===")
    etat = [[0]*4 for _ in range(4)] # Matrice vide
    cle_tour = [[0x11]*4, [0x22]*4, [0x33]*4, [0x44]*4] # 4 mots de test
    
    add_round_key(etat, cle_tour)
    print("État XORé avec la clé (chaque colonne prend la valeur de son mot) :")
    for ligne in etat: print([hex(v) for v in ligne])