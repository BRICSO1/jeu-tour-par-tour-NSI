# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 09:45:35 2025

@author: Arthur
"""
from Player import Player
from random import randint
from Perso import Perso

def saut_de_page(nb_lignes):
    for i in range(nb_lignes):
        print("")


def tour(player_actif, player_cible):
    print(player_actif.get_nom(), " a ", player_actif.get_vie(), "PV et a ", player_actif.get_energie(), " énergie(s)")
    print(player_cible.get_nom(), " a ", player_cible.get_vie(), "PV, et a ", player_cible.get_energie(), " énergie(s)")
    saut_de_page(1)
    print("Tapez 1 pour attaquer, 2 pour accéder aux objets")
    choix = int(input("> "))

    if choix == 1:
        print("=== Liste des attaques ===")
        attaques = player_actif.get_attaques()

        for i, att in enumerate(attaques):
            print(i, "-", att)

        idx = int(input("Choisissez l'attaque : "))
        attaque = attaques[idx]
        if idx == 7:
            player_actif.blesser(attaque)
        else : 
            player_cible.blesser(attaque)

    elif choix == 2:
        print("Pas d'objet, vous passez le tour.")
    else:
        print("Choix invalide.")


# création du joueur 1
nom1 = input("Nom du joueur 1 : ")
elem1 = input("Élément du joueur 1 : ")

perso1 = Perso(elem1)
while not perso1.element_valide():
    print("Élément invalide, réessayez.")
    elem1 = input("> ")
    perso1.set_element(elem1)

joueur1 = Player(nom1, perso1)

saut_de_page(1)

# création du joueur 2
nom2 = input("Nom du joueur 2 : ")
elem2 = input("Élément du joueur 2 : ")

perso2 = Perso(elem2)
while not perso2.element_valide():
    print("Élément invalide, réessayez.")
    elem2 = input("> ")
    perso2.set_element(elem2)

joueur2 = Player(nom2, perso2)

saut_de_page(1)

# Choix du joueur + combat
tour_actuel = randint(0, 1)

while joueur1.is_alive() and joueur2.is_alive():

    if tour_actuel % 2 == 0:
        print("C'est au tour de", joueur1.get_nom())
        tour(joueur1, joueur2)
    else:
        print("C'est au tour de", joueur2.get_nom())
        tour(joueur2, joueur1)

    tour_actuel += 1
# fin du jeu 
print("Fin du combat !")
if joueur1.is_alive():
    print(joueur1.get_nom(), "a gagné !")
else:
    print(joueur2.get_nom(), "a gagné !")
