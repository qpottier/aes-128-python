def bytes_to_matrix(text_bytes):
    """
    Convertit un bloc de 16 octets en une matrice 4x4.
    Dans l'AES, le remplissage se fait colonne par colonne.
    """
    assert len(text_bytes) == 16, "Le bloc doit faire exactement 16 octets."
    
    matrix = [[0]*4 for _ in range(4)]
    for i in range(16):
        row = i % 4
        col = i // 4
        matrix[row][col] = text_bytes[i]
    return matrix

def matrix_to_bytes(matrix):
    """
    Reconvertit la matrice 4x4 en un bloc plat de 16 octets.
    La lecture se fait colonne par colonne.
    """
    result = bytearray()
    for col in range(4):
        for row in range(4):
            result.append(matrix[row][col])
    return bytes(result)

def xor_words(word1, word2):
    """
    Effectue un XOR octet par octet entre deux mots de 4 octets.
    utilisé dans l'algorithme de key expansion
    """
    return [word1[0] ^ word2[0], word1[1] ^ word2[1], word1[2] ^ word2[2], word1[3] ^ word2[3]]

if __name__ == "__main__":
    print("=== Test des fonctions utils ===")
    texte = b"0123456789ABCDEF"
    matrice = bytes_to_matrix(texte)
    print("Texte original :", texte)
    print("Matrice (les 4 premiers octets forment la 1ère colonne) :")
    for ligne in matrice:
        print([chr(c) for c in ligne])
    print("Reconversion   :", matrix_to_bytes(matrice))