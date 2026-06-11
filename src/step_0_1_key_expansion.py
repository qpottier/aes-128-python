# Ce module contient l'Algorithm 4 du cours pour dériver les 11 clés de tour.

from step_2_sub_bytes import sub_word
from step_0_utils import xor_words

def rot_word(word):
    """Décalage circulaire d'un octet vers la gauche dans un mot de 4 octets."""
    return [word[1], word[2], word[3], word[0]]

def key_expansion(key):
    """
    Algorithm 4 KEYEXPANSION(key) du cours.
    Transforme la clé maître de 16 octets en 44 mots (11 clés de tour).
    """
    RCon = [
        [0x00, 0x00, 0x00, 0x00], [0x01, 0x00, 0x00, 0x00], [0x02, 0x00, 0x00, 0x00],
        [0x04, 0x00, 0x00, 0x00], [0x08, 0x00, 0x00, 0x00], [0x10, 0x00, 0x00, 0x00],
        [0x20, 0x00, 0x00, 0x00], [0x40, 0x00, 0x00, 0x00], [0x80, 0x00, 0x00, 0x00],
        [0x1b, 0x00, 0x00, 0x00], [0x36, 0x00, 0x00, 0x00]
    ]

    w = [[0]*4 for _ in range(44)]

    for i in range(4):
        w[i] = [key[4*i], key[4*i + 1], key[4*i + 2], key[4*i + 3]]

    for i in range(4, 44):
        temp = w[i - 1]
        if i % 4 == 0:
            temp = xor_words(sub_word(rot_word(temp)), RCon[i // 4])
        w[i] = xor_words(w[i - 4], temp)

    return w

if __name__ == "__main__":
    print("=== Test du module key_expansion ===")
    cle = b"Thats my Kung Fu"
    mots = key_expansion(cle)
    print("Clé initiale :", cle)
    print("w[4] calculé :", [hex(b) for b in mots[4]])
    print("w[4] attendu : ['0xe2', '0x32', '0xfc', '0xf1']")