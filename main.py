from utils import display_graph_from_dict, build_graph_from_dict
from graph import ajouter_noeud, ajouter_arete

graphe = {
    'A': ['B'], 
    'C': ['A', 'B'],
    'D': ['C'],
    'E': ['D', 'C']
}

#display_graph_from_dict(graphe)


# Ajout de noeuds
ajouter_noeud(graphe, 'X')
ajouter_noeud(graphe, 'Y')
ajouter_noeud(graphe, 'C')


#display_graph_from_dict(graphe)


# Ajout d'arêtes
ajouter_arete(graphe, 'X', 'B')
ajouter_arete(graphe, 'Y', 'C')


display_graph_from_dict(graphe)


# Tentative d'ajout d'un noeud existant
ajouter_noeud(graphe, 'A')
#display_graph_from_dict(graphe)


# Tentative d'ajout d'une arête existante
ajouter_arete(graphe, 'A', 'B')
#display_graph_from_dict(graphe)
sudo apt update
sudo apt install git


# Tentative d'ajout d'une arête avec un noeud inexistant
try:
    ajouter_arete(graphe, 'A', 'D')
except ValueError as e:
    print("Erreur:", e)

#display_graph_from_dict(graphe)