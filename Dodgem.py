from colorama import Fore, Style, init # Pour colorer le texte dans le terminal
init(autoreset=True)

def newBoard(n):
    lVide = []
    for i in range(n):
        lVide.append(['.']*n)  # Utilise '.' pour les cases vides
    # Place les 'x' sur la première ligne (sauf coin bas droite)
    for j in range(n-1, 0, -1):
        lVide[n-1][j] = 'x'
    # Place les 'o' sur la première colonne (sauf coin haut gauche)
    for i in range(n-1):
        lVide[i][0] = 'o'
    return lVide

def displayBoard(board, n):
    print("")
    for i in range(n):
        print(f"{i+1:2} | ", end=' ')
        for j in range(n):
            if board[i][j] == 0 or board[i][j] == '.':
                print('.', end=' ')
            elif board[i][j] == 'x' or board[i][j] == 'r':
                print(Fore.RED + 'x' + Style.RESET_ALL, end=' ')
            elif board[i][j] == 'o' or board[i][j] == 'b':
                print(Fore.BLUE + 'o' + Style.RESET_ALL, end=' ')
        print("")
    print(" "*5 , end='') #espace avant les tirets
    print(f"{'--'*n}", end='\n') #le '>{n*2}' permet d'aligner les tirets en fonction de la taille du plateau
    print(f" "*(6), end='') #espace avant les numéros de colonnes
    for i in range(n):
        print(f"{i+1}", end=' ')
    print("")

def possiblePawn(board, n, player, i, j):
    directions = []
    if player == 1: # Joueur 'x' (rouge) peut se déplacer vers le bas ou la droite
        directions = [(0, 1), (1, 0), (0, -1)]
    else: # Joueur 'o' (bleu) peut se déplacer vers le haut ou la gauche
        directions = [(0, 1), (1, 0), (-1, 0)]
    #moves = []
    for dr, dc in directions: # Je rajoute des tuples pour vérifier les 3 directions possibles et 'dr' et 'dc' prennent les 2 valeurs qu'il y a dans un tuple
        nr, nc = i-dr, j+dc # je soustrait dr à i et j ajoute dc à j pour obtenir les nouvelles coordonnées
        if player == 1: 
            if  nr < 0 : # Vérifie que le pion a atteint la fin du plateau
                return True
            elif 0 <= nc < n and 0 <= nr < n and board[nr][nc] == '.':
                return True
        else:
            if nc >= n : # Vérifie que le pion a atteint la fin du plateau
                return True
            elif 0 <= nc < n and 0 <= nr < n and board[nr][nc] == '.':
                return True
    return False

def selectPawn(board, n, player):
    print(f"\nAu joueur {player} ({'x' if player==1 else 'o'}) de jouer\n")
    while True:
        try: # Gestion des erreurs de saisie
            r = int(input(f"Choisir un numéro de ligne (1-{n}) : ")) - 1
            c = int(input(f"Choisir un numéro de colonne (1-{n}) : ")) - 1
            if 0 <= r < n and 0 <= c < n and board[r][c] in ('x','o'):# Vérifie que la case existe et n'est pas vide
                if (player == 1 and board[r][c] == 'x') or (player == 2 and board[r][c] == 'o'):
                    if possiblePawn(board, n, player, r, c):
                        return r, c
                    else:
                        print("Le pion sélectionné ne peut pas se déplacer.")
                else:
                    print("Vous devez sélectionner l'un de vos propres pions.")
            else:
                print("Sélection invalide ou case vide.")
        except ValueError: # Gestion des erreurs de conversion en int
            print("Veuillez entrer des nombres valides.")

def possibleMoves(board, n, player, i, j, m):
    fin = False
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)] # Haut, Droite, Bas, Gauche
    dr, dc = directions[m]
    nr, nc = i - dr, j + dc # nr déplacement en colonne : '|' et nc déplacement en ligne : '-'
    if player == 1: 
        if  nr < 0 : # Vérifie que le pion a atteint la fin du plateau
            fin = True
            return True, fin
        elif 0 <= nc < n and 0 <= nr < n and board[nr][nc] == '.':
            return True, fin
    else:
        if nc >= n : # Vérifie que le pion a atteint la fin du plateau
            fin = True
            return True, fin
        elif 0 <= nc < n and 0 <= nr < n and board[nr][nc] == '.':
            return True, fin
    return False, fin

def selectMove(board, n, player, i, j):
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    print("")
    while True:
        try:
            print("Choisir la direction du mouvement (1 pour Nord, 2 pour Est, 3 pour Sud et 4 pour Ouest) : ")
            choice = int(input()) - 1
            if 0 <= choice < 4:
                condition, fin = possibleMoves(board, n, player, i, j, choice)
                if condition:
                    return choice, fin
                else:
                    print("Mouvement invalide dans cette direction.")
            else:
                print("Veuillez entrer un nombre entre 1 et 4.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")

def move(board, player, i, j, m, fin):
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    dr, dc = directions[m]
    nr, nc = i - dr, j + dc
    if fin:
        board[i][j] = '.'
    else:
        board[nr][nc] = 'x' if player == 1 else 'o'
        board[i][j] = '.'
    return board

def win(board,n, direction, player):
    if player == 1 and direction == 0 and all(board[i][j] != 'x' for j in range(n) for i in range(n)): # Vérifie si un pion 'x' a atteint la dernière ligne
        return True
    elif player == 2 and direction == 1 and all(board[i][j] != 'o' for i in range(n) for j in range(n)): # Vérifie si un pion 'o' a atteint la première colonne (si il en reste dans le plateau)
        return True
    return False

def dodgem(n):
    board = newBoard(n)
    # Initialisation du plateau
    for i in range(n):
        for j in range(n):
            if (i == n-1 and j > 0) or (j == 0 and i < n-1): # Place les pions de départ (donc évite les coins)
                continue
            board[i][j] = '.'
    player = 1
    displayBoard(board, n)
    while True:
        if any(board[i][j] == ('x' if player == 1 else 'o') and possiblePawn(board, n, player, i, j) for i in range(n) for j in range(n)): # Vérifie si le joueur peut encore jouer
            r, c = selectPawn(board, n, player)
            m, fin = selectMove(board, n, player, r, c)
            board = move(board, player, r, c, m, fin)
            displayBoard(board, n)
            if win(board, n, m, player):
                print(f"Le joueur {player} ({'x' if player==1 else 'o'}) a gagné !")
                break
            player = 2 if player == 1 else 1
        else:
            print(f"Le joueur {2 if player == 1 else 1} ({'x' if player==2 else 'o'}) a gagné !")
            break

n=3
dodgem(n)