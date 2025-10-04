




def ajouter_noeud(graphe: dict, noeud: str):
    if noeud not in graphe:
        graphe[noeud] = []

def ajouter_arete(graphe: dict, noeud1: str, noeud2: str):
    if noeud1 not in graphe or noeud2 not in graphe:
        #raise ValueError("Un des noeuds n'existe pas dans le graphe.")
        ajouter_noeud(graphe, noeud2)
        ajouter_noeud(graphe, noeud1)
    if noeud2 not in graphe[noeud1]:
        
        graphe[noeud1].append(noeud2)
    if noeud1 not in graphe[noeud2]:
        
        graphe[noeud2].append(noeud1)
