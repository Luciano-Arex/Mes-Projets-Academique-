def generate_and_r1_r1_0():
    # Opcode AND = 0101 (binaire) -> 0x5
    opcode = 0x5
    # DR = R1 = 1 (3 bits)
    dr = 0x1
    # SR1 = R1 = 1 (3 bits)
    sr1 = 0x1
    # mode = 1 (immédiat)
    mode = 1
    # imm5 = 0 (valeur immédiate 5 bits)
    imm5 = 0

    # Construction du mot 16 bits
    instruction = (opcode << 12) | (dr << 9) | (sr1 << 6) | (mode << 5) | imm5
    return instruction


def decode_and_execute(instruction, registers):
    opcode = (instruction >> 12) & 0xF
    if opcode != 0x5:
        raise ValueError("Instruction non AND")

    dr = (instruction >> 9) & 0x7
    sr1 = (instruction >> 6) & 0x7
    mode = (instruction >> 5) & 0x1

    if mode == 1:
        imm5 = instruction & 0x1F
        if imm5 & 0x10:  # extension de signe
            imm5 -= 0x20
        registers[dr] = registers[sr1] & imm5
    else:
        sr2 = instruction & 0x7
        registers[dr] = registers[sr1] & registers[sr2]

    return registers


# -----------------------------------------------------------
#    ➤ CODE À AJOUTER (CE QUI ÉTAIT DEMANDÉ DANS LE TP)
# -----------------------------------------------------------

def generate_add_r0_r1_5():
    """
    Génère l'instruction LC-3 suivante :
        ADD R0, R1, #5

    Format ADD (comme AND) :
        [ opcode (4) | DR (3) | SR1 (3) | mode (1) | imm5 / SR2 (5) ]
    """

    # Opcode de ADD en LC-3 : 0001 (binaire) = 0x1
    opcode = 0x1

    # DR = R0 → 000 en binaire
    dr = 0x0

    # SR1 = R1 → 001 en binaire
    sr1 = 0x1

    # mode = 1 → on utilise une constante immédiate (imm5)
    mode = 1

    # imm5 = 5 → 00101 en binaire.
    # On masque avec 0x1F pour s'assurer de rester sur 5 bits.
    imm5 = 5 & 0x1F

    # Construction de l'instruction 16 bits :
    # opcode (15–12) | DR (11–9) | SR1 (8–6) | mode (5) | imm5 (4–0)
    instruction = (opcode << 12) | (dr << 9) | (sr1 << 6) | (mode << 5) | imm5

    return instruction


def decode_and_execute_add(instruction, registers):
    """
    Décode une instruction ADD et l'exécute sur le tableau de registres.

    Gère les deux modes :
    - ADD DR, SR1, imm5  (mode = 1)
    - ADD DR, SR1, SR2   (mode = 0))                  S
    """

    # Récupération de l'opcode (bits 15–12)
    opcode = (instruction >> 12) & 0xF

    # Vérification que l'instruction est bien un ADD
    if opcode != 0x1:
        raise ValueError("Instruction non ADD")

    # DR : bits 11–9
    dr = (instruction >> 9) & 0x7

    # SR1 : bits 8–6
    sr1 = (instruction >> 6) & 0x7

    # mode : bit 5 (0 = registre, 1 = imm5)
    mode = (instruction >> 5) & 0x1

    if mode == 1:
        # Mode immédiat : imm5 sur 5 bits (bits 4–0)
        imm5 = instruction & 0x1F

        # Extension de signe pour imm5 (comme pour AND)
        if imm5 & 0x10:      # si le bit de signe est à 1 → valeur négative
            imm5 -= 0x20     # on passe de 0..31 à -16..15

        # Addition registre + immédiat
        registers[dr] = registers[sr1] + imm5
    else:
        # Mode registre : SR2 = bits 2–0
        sr2 = instruction & 0x7

        # Addition registre + registre
        registers[dr] = registers[sr1] + registers[sr2]

    return registers


# -----------------------------------------------------------
#                EXÉCUTION EXEMPLE
# -----------------------------------------------------------

# Initialisation de 8 registres à 0 : R0, R1, ..., R7
regs = [0] * 8

# On place une valeur dans R1 pour tester les instructions
regs[1] = 1234

# -----------------------
# 1) AND R1, R1, #0
# -----------------------
instruction_hex = generate_and_r1_r1_0()
print(f"Instruction AND R1, R1, 0 codée en hex: 0x{instruction_hex:04X}")

# Exécution de l'instruction AND sur les registres
regs = decode_and_execute(instruction_hex, regs)
print(f"Valeur de R1 après AND : {regs[1]}")  # devrait être 0, car x & 0 = 0

# -----------------------
# 2) ADD R0, R1, #5
# -----------------------
instruction_hex = generate_add_r0_r1_5()
print(f"Instruction ADD R0, R1, 5 codée en hex: 0x{instruction_hex:04X}")

# Exécution de l'instruction ADD sur les registres
regs = decode_and_execute_add(instruction_hex, regs)
print(f"Valeur de R0 après ADD : {regs[0]}")  # R0 = R1 + 5 (donc 0 + 5 ici, car R1 vaut 0 après le AND)