# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 09:48:37 2025

@author: Arthur
"""

class Attaque :
    def __init__(self,precision, puissance, cout, nom,element="Normal"):
        """
        Classe Attaque
        permet de stocker les informations d'une attaque
        :param precision: Precision de l'attaque (int)
        :param puissance: Puissance de l'attaque (int)
        :param cout: Coût en énergie de l'attaque (int)
        :param element: Élément de l'attaque (str) pour un bonus de dégât si synergie avec l'élément du personnage ou l'élément du perso adverse
        :param nom: Nom de l'attaque (str)
        :self.attaque: liste des attaques prédéfinies
        :return: None
        """
        self.precision = precision
        self.puissance = puissance
        self.cout = cout
        self.element = element
        self.nom = nom

    # Getters
    def get_precision(self):
        return self.precision

    def get_puissance(self):
        return self.puissance

    def get_cout_attaque(self):
        """Renvoie le coût d'utilisation de l'attaque."""
        return self.cout

    def get_element(self):
        return self.element

    # Setters
    def set_precision(self, precision):
        self.precision = precision

    def set_puissance(self, puissance):
        self.puissance = puissance

    def set_cout(self, cout):
        self.cout = cout

    def set_element(self, element):
        self.element = element

    # Affichage
    def __str__(self):
        return self.nom
