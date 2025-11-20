# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 09:46:19 2025

@author: Arthur
"""
from Attaque import * 

class Perso:
    def __init__(self, element="Normal"): # element = 'Normal' valeur par défaut s'il n'y pas de valeur à l'arguement(évite des erreurs)
        """
        Classe personnage 
        permet de stocker les informations d'un personnage (permet à la classe player du joueur adverse à pouvoir se blesser)
        :param element: Élément du personnage (ex: Feu, Eau, Terre, Air)
        :param liste_attaques: Liste des attaques du personnage en fonction de sa classe et de son élément        
        """
        self.classe=""
        self.element=element
        self.liste_attaques=[]
    def ajout_attaque(self,attaque):
        """
        fonction pour ajouter une attaque à la liste des attaques du personnage (plus simple pour la classe Player )
        entrée : attaque : objet de la classe Attaque
        sortie : None
        """
        self.liste_attaques.append(attaque)
    def element_valide (self):
        if self.element in ["Feu","Eau","Terre","Air","Glace","Electrique","Normal"]: # liste des elements valides à augmenter si des idées viennent
            return True
        return False
    #getters et setters
    def get_classe(self):
        return self.classe
    def get_element(self):
        return self.element
    def get_liste_attaques(self):
        return self.liste_attaques
    def set_classe(self,classe):
        self.classe=classe
    def set_element(self,element):
        self.element=element
    def intialisation(self):
        """
        Permet de creer et de stocker les perso perédfinis 
        """
        archer=Perso()
        mage= Perso()
        return [archer,mage]
    def attaque(self):
        if self.liste_attaques==[]:
            a=attaque()
            self.liste_attaques.append(a)
