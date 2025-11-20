# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 09:45:35 2025

@author: Arthur
"""

from Player import Player
from random import randint
from Perso import Perso
# initialisation des fonction
def saut_de_page(a):
    '''
    Fonction qui ajoute des sauts de page pour une meilleure lisibilite.
    entrees : a (int) : le nombre de sauts de page à  ajouter
    sorties : str
    '''
    for i in range (a) :
        print(' ')

def tour (classPlayer1,classPlayer2):

    '''
    Fonction qui gère le tour d'un joueur.
    Entrees : classPlayer1 (Player) : le joueur qui joue son tour // classPlayer2 (Player) : le joueur adverse
    Sorties : None
    '''
    a=int(input(' Tappez 1 pour acceder au menu des attaques, tapez 2 pour acceder au menu des objets (pas implementé)'))
    saut_de_page(1)
    if a==1:
        # Affiche toutes les attaques 
        for i in range(len(classPlayer1.get_attaques())):
            print(i, ' ', classPlayer1.get_attaques()[i])
        a= int(input('choissiez votre attaque : '))
        
    elif a==2: 
        # afficheras touts les objets (pas implemente)
      for i in range(len(classPlayer1.objets())):
          print('rien pour le moment, vous sautez votre tour')
    else:
        print(' Veuillez choisir 1 ou 2. Pour rappel, 1 sert à  attaquer, et 2 sert à  se soigner.')
        saut_de_page(1)

# Initialisation des joueurs
a=input(' Entrez le nom du joueur 1 : ')
a1=input('Entrez votre élément : ')
# check si l'élément est valide sinon permet de réesseyer
preplayer1=Perso(a1)
while preplayer1.element_valide()==False:
    print('réesseyer')
    a1=input('Entrez votre élément : ')
    preplayer1.set_element(a1)
joueur1=Player(a,Perso(a1))

saut_de_page(1)
b=input(' Entrez le nom du joueur 2 : ')
b1=input('Entrez votre élément : ')
preplayer1=Perso(b1)
while preplayer1.element_valide()==False:
    print('réesseyer')
    a1=input('Entrez votre élément : A')
    preplayer1.set_element(b1)
joueur1=Player(b,Perso(b1))

joueur2=Player(b,Perso(b1))
saut_de_page(1)
# choix des persos
joueur1.set_class(Perso(b1))
# affichage des informations des joueurs
print(' Le joueur 1 s\'appelle ',joueur1.get_nom(), '.')
saut_de_page(1)
print(joueur1.get_nom(),' a ',(joueur1.get_vie()), ' point de vie.')
saut_de_page(1)
print(joueur2.get_nom(),' s\'appelle ',(joueur2.get_nom()),'.')
saut_de_page(1)
print(joueur2.get_nom(), ' a ' ,(joueur2.get_vie()), 'point de vie.')
saut_de_page(1)
# Début du combat
debut=randint(0,1)
# Boucle principale du combat
while joueur1.is_alive() and joueur2.is_alive():
    # Tour du joueur
	if debut%2==0:
		print(' C\'est au tour de ',  joueur1.get_nom() , ' de jouer.')
		print('')
		tour(joueur1,joueur2)
	else :
		print(' C\'est au tour de ', joueur2.get_nom() , ' de jouer.')
		print('')
		tour(joueur2,joueur1)
    # permet le changement de tour et de joueur
	debut=debut+1