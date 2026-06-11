def binary_to_field(byte_val):
    """Convertit un octet en élément du corps fini"""
    return byte_val

def field_to_binary(field_val):
    """Reconvertit un élément du corps fini en octet."""
    return field_val

def field_mult(factor, val):
    """
    Multiplication de polynômes  modulo m(x) = x^8 + x^4 + x^3 + x + 1.
    'factor' est généralement x (2) ou x+1 (3).
    """
    if factor == 2:
        res = val << 1
        if val & 0x80:  # Dépassement de 8 bits
            res ^= 0x1b
        return res & 0xff
    elif factor == 3:
        res_mult_x = val << 1
        if val & 0x80:
            res_mult_x ^= 0x1b
        res_mult_x &= 0xff
        return res_mult_x ^ val
    else:
        raise ValueError("FIELDMULT implémenté uniquement pour 2 et 3")

def mix_column(c):
    """Mélange une seule colonne en respectant l'Algorithme 3 du cours."""
    t = [binary_to_field(c[i]) for i in range(4)]
    x, x_plus_1 = 2, 3
    
    u0 = field_mult(x, t[0]) ^ field_mult(x_plus_1, t[1]) ^ t[2] ^ t[3]
    u1 = field_mult(x, t[1]) ^ field_mult(x_plus_1, t[2]) ^ t[3] ^ t[0]
    u2 = field_mult(x, t[2]) ^ field_mult(x_plus_1, t[3]) ^ t[0] ^ t[1]
    u3 = field_mult(x, t[3]) ^ field_mult(x_plus_1, t[0]) ^ t[1] ^ t[2]
    
    u = [u0, u1, u2, u3]
    for i in range(4):
        c[i] = field_to_binary(u[i])
    return c

def mix_columns(state):
    """Applique MIXCOLUMN à chaque colonne de la matrice d'état."""
    for col_idx in range(4):
        colonne = [state[0][col_idx], state[1][col_idx], state[2][col_idx], state[3][col_idx]]
        mix_column(colonne)
        state[0][col_idx], state[1][col_idx], state[2][col_idx], state[3][col_idx] = colonne
    return state

if __name__ == "__main__":
    print("=== Test du module mix_columns ===")
    colonne_test = [0xd4, 0xbf, 0x5d, 0x30] # Valeurs classiques de test AES
    print("Colonne initiale :", [hex(v) for v in colonne_test])
    mix_column(colonne_test)
    print("Après MIXCOLUMN  :", [hex(v) for v in colonne_test])