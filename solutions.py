
def solution(labyrinthe):

    # Vérifier si la grille est vide
    if not labyrinthe or not labyrinthe[0]:
        return None

    lignes = len(labyrinthe)
    colonnes = len(labyrinthe[0])

    # Rechercher le départ S
    depart = None
    destination = None

    for i in range(lignes):
        for j in range(colonnes):
            if labyrinthe[i][j] == 'S':
                depart = (i, j)
            elif labyrinthe[i][j] == 'D':
                destination = (i, j)

    # Vérifier que S et D existent
    if depart is None or destination is None:
        return None

    # Initialiser la file et les cases visitées
    file = [depart]
    visites = {depart}

    # Mémoriser le parent de chaque case
    parents = {depart: None}

    # Les quatre directions possibles
    directions = [
        (-1, 0),  # Haut
        (1, 0),   # Bas
        (0, -1),  # Gauche
        (0, 1)    # Droite
    ]

    # Parcours en largeur (BFS)
    while file:

        courant = file.pop(0)

        # Destination trouvée
        if courant == destination:

            chemin = []
            position = destination

            while position is not None:
                chemin.append(position)
                position = parents[position]

            chemin.reverse()
            return chemin

        i, j = courant

        # Explorer les quatre voisins
        for di, dj in directions:

            ni = i + di
            nj = j + dj

            # Vérifier les limites de la grille
            if 0 <= ni < lignes and 0 <= nj < colonnes:

                voisin = (ni, nj)

                # Vérifier que la case est libre et non visitée
                if labyrinthe[ni][nj] != 1 and voisin not in visites:

                    visites.add(voisin)
                    parents[voisin] = courant
                    file.append(voisin)

    # Aucun chemin trouvé
    return None

