# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 09:46:19 2025

@author: Arthur
"""
from StockAttaque import Stock_Attaque

class Perso:
    def __init__(self, element="Normal"):
        """
        Objet représentant un personnage (classe du joueur).
        """
        self.classe = ""
        self.element = element

        # Stock_Attaque contient toutes les attaques prédéfinies
        a = Stock_Attaque()

        # On copie la liste pour éviter de la partager entre tous les personnages
        self.liste_attaques = list(a.liste_attaque)


    def ajout_attaque(self, attaque):
        """Ajoute une attaque personnalisée au personnage."""
        self.liste_attaques.append(attaque)


    def element_valide(self):
        """Vérifie si l'élément est dans la liste autorisée."""
        elements_valides = ["Feu", "Eau", "Terre", "Air", "Glace", "Electrique", "Normal"]
        return self.element in elements_valides


    # GETTERS
    def get_classe(self):
        return self.classe

    def get_element(self):
        return self.element

    def get_liste_attaques(self):
        return self.liste_attaques


    # SETTERS
    def set_classe(self, classe):
        self.classe = classe

    def set_element(self, element):
        self.element = element



