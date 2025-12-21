# Mes-Projets-Academique-
TP3 ARCHITECTURE DES ORDINATEURS SIF1053 AUTOMNE 2025

1. Introduction
Ce laboratoire avait pour objectif d’implémenter en Python la génération, le décodage et l’exécution de deux instructions du processeur LC-3 :
● AND R1, R1, 0
● ADD R0, R1, 5
Les instructions LC-3 suivent un format codé sur 16 bits, regroupant un opcode, des registres et un mode immédiat. Ce travail permet de comprendre la traduction assembleur → machine ainsi que la simulation du fonctionnement de registres.
Ce document présente : ✔️ les étapes d'exécution ✔️ les explications du code ✔️ les captures d’écran exécutées en console ✔️ une conclusion générale
2. Encodage des instructions LC-3
2.1 Format LC-3 (16 bits)
Les instructions LC-3 sont découpées ainsi :
Bits
Rôle
15–12
Opcode
11–9
DR (registre destination)
8–6
SR1 (registre source 1)
5
Mode (0 = registre, 1 = immédiat)
4–0
Imm5 (si mode=1)
2.2 Encodage de AND R1, R1, 0
● Opcode = 0101
● DR = R1 = 001
● SR1 = 001
● Mode = 1
● imm5 = 00000
Code binaire : 0101 001 001 1 00000 Code hexadécimal : 0x5260
2.3 Encodage de ADD R0, R1, 5
● Opcode = 0001
● DR = 000
● SR1 = 001
● Mode = 1
● imm5 = 00101
Code binaire : 0001 000 001 1 00101 Code hexadécimal : 0x1025
3. Description du Code Python
Le programme comprend quatre fonctions :
✔️
generate_and_r1_r1_0()
Construit l’instruction AND avec un décalage binaire (shifts).
Rôle global
Cette fonction fabrique (encode) une instruction LC-3 qui correspond à :
AND R1, R1, #0
Donc après exécution, R1 devient 0, peu importe sa valeur avant.
➤ Comment elle fait :
● Elle met l’opcode AND (=5)
● Elle dit que le résultat va dans R1
● Elle dit que l’opération utilise R1
● Elle indique qu’on utilise un nombre immédiat (#0)
● Elle place tout ça dans un entier 16 bits (l’instruction LC-3)
À la fin, elle renvoie le nombre qui représente l’instruction.
✔️
decode_and_execute()
Décode les champs de bits puis exécute l’opération AND en simulant les registres.
Rôle global
Cette fonction décodе une instruction LC-3 (que tu as construite avant) et l’exécute sur un tableau de registres registers.
Elle gère l’instruction AND dans ses deux formes :
● AND DR, SR1, imm5 (mode = 1)
● AND DR, SR1, SR2 (mode = 0)
➤ Étapes simples :
1. Elle vérifie que l’instruction est bien un AND
2. Elle lit :
○ le registre destination (DR)
○ le registre source (SR1)
○ le mode (0 = registre, 1 = nombre immédiat)
3. Deux cas :
○ Mode 1 → AND avec un nombre (imm5) → fait : R[DR] = R[SR1] AND imm5
○ Mode 0 → AND avec un autre registre → fait : R[DR] = R[SR1] AND R[SR2]
Elle met le résultat dans registers[DR].
✔️
generate_add_r0_r1_5()
Construit l’instruction ADD avec imm5 = 5.
Elle fabrique l’instruction :
ADD R0 = R1 + 5
➤ Comment :
● opcode de ADD = 1
● DR = R0
● SR1 = R1
● mode = immédiat
● imm5 = 5
Elle assemble tout ça en une instruction 16 bits et la renvoie.
✔️
decode_and_execute_add()
Décode et exécute l’addition, avec extension de signe si nécessaire.
Chaque fonction reproduit fidèlement le format LC-3.
Elle lit une instruction ADD et l’exécute sur les registres.
➤ En résumé :
1. Vérifie que c’est une instruction ADD
2. Lit :
○ DR (où mettre le résultat)
○ SR1 (premier registre source)
○ mode (imm5 ou registre)
3. Deux cas :
○ mode = 1 → ADD avec immédiat → calcule : R[DR] = R[SR1] + imm5
○ mode = 0 → ADD avec registre → calcule : R[DR] = R[SR1] + R[SR2]
Puis elle renvoie les registres mis à jour.
4. Captures d’écran (à insérer)
📸 Capture 1 – Exécution de programme.py
📸 Capture 2 – Contenu du programme dans l’éditeur ( VS Code).



5. Résultats
Instruction
Effet attendu
Valeur obtenue
AND R1,R1,0
remet R1 à 0
R1 = 0
ADD R0,R1,5
ajoute 5 à R1
R0 = 0 + 5 = 5 (ou 1234 + 5 selon l’ordre d’exécution)
Le programme fonctionne conformément au comportement officiel du LC-3.
6. Conclusion
Ce TP a permis de comprendre :
● l’encodage des instructions assembleur LC-3 en binaire et hexadécimal
● l’utilisation des opérations de décalage et de masquage en Python
● la structure des instructions et des registres
● la simulation du comportement d’un processeur simple
Les fonctions développées respectent entièrement les spécifications et les résultats obtenus confirment le bon fonctionnement de l’implémentation.
