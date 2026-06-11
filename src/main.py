from step_0_utils import bytes_to_matrix, matrix_to_bytes
from step_1_add_round_key import add_round_key
from step_2_sub_bytes import sub_bytes
from step_3_shift_rows import shift_rows
from step_4_mix_columns import mix_columns
from step_0_1_key_expansion import key_expansion

def aes_encrypt(texte_clair, cle_secrete):
    """
    Exécute le chiffrement AES-128 complet sur un bloc de 16 octets.
    """
    assert len(texte_clair) == 16, "Le bloc doit faire 16 octets."
    assert len(cle_secrete) == 16, "La clé AES-128 doit faire 16 octets."
    
    # Génération des 11 clés de tour
    mots_cle = key_expansion(cle_secrete)
    
    # 1. Initialisation
    state = bytes_to_matrix(texte_clair)
    k_0 = [mots_cle[0], mots_cle[1], mots_cle[2], mots_cle[3]]
    add_round_key(state, k_0)
    
    # 2. Les 9 premiers tours principaux
    for i in range(1, 10):
        sub_bytes(state)
        shift_rows(state)
        mix_columns(state)
        
        # Clé de tour correspondante
        k_i = [mots_cle[4*i], mots_cle[4*i + 1], mots_cle[4*i + 2], mots_cle[4*i + 3]]
        add_round_key(state, k_i)
        
    # 3. Le 10ème tour (SANS MixColumns)
    sub_bytes(state)
    shift_rows(state)
    
    # 4. Ajout de la dernière clé
    k_10 = [mots_cle[40], mots_cle[41], mots_cle[42], mots_cle[43]]
    add_round_key(state, k_10)
    
    # 5. Extraction du texte chiffré
    return matrix_to_bytes(state)

if __name__ == "__main__":
    print("=== EXÉCUTION DE L'AES-128 bits ===")
    
    # Exemple avec l'exercice 12 pour vérifier les résultats obtenus
    texte_clair = b"Two One Nine Two"
    cle_secrete = b"Thats my Kung Fu"
    
    print(f"Texte clair  (ASCII) : '{texte_clair.decode()}'")
    print(f"Clé secrète  (ASCII) : '{cle_secrete.decode()}'")
    
    texte_chiffre = aes_encrypt(texte_clair, cle_secrete)
    
    resultat_hex = " ".join([f"{b:02X}" for b in texte_chiffre])
    attendu      = "29 C3 50 5F 57 14 20 F6 40 22 99 B3 1A 02 D7 3A"
    
    print("\n=== RÉSULTAT ===")
    print(f"Ciphertext calculé : {resultat_hex}")
    print(f"Ciphertext attendu : {attendu}")
    
    if resultat_hex == attendu:
        print("\n SUCCÈS ! L'algorithme est implémenté correctement.")
    else:
        print("\n ERREUR : Le résultat ne correspond pas.")