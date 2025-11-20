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
        self.precision=precision
        self.puissance=puissance
        self.cout=cout
        self.element=element
        self.nom=nom
        self.attaque=self.stockAttaque()
    # getters et setters
    def get_precision(self):
        return self.precision
    def get_puissance(self):
        return self.puissance
    def get_cout(self):
        return self.cout
    def get_element(self):
        return self.element
    def set_precision(self,precision):
        self.precision=precision
    def set_puissance(self,puissance):
        self.puissance=puissance
    def set_cout(self,cout):
        self.cout=cout
    def set_element(self,element):
        self.element=element

    def stockAttaque(self):
        """
        fonction qui stocke et crée les attaques prédéfinies
        """
        attaque8=Attaque(0,0,0," débug") # Attaque de debug impossible à utiliser
        attaque1=Attaque(90, 20, 10, "boule de feu","Feu")
        attaque2=Attaque(80, 25, 15, "Eau", "jet d'eau")
        attaque3=Attaque(85, 15, 5, "Terre", "coup de poing terreux")
        attaque4=Attaque(95, 10, 5, "Air", "coup de vent")
        attaque5=Attaque(70, 30, 20, "Electrique", "éclair")
        attaque6=Attaque(100, 5, 2, "Normal", "Coup de base ")# attaque basique sans élément, attaque de remplissage et de debug
        attaque7=Attaque(30, 100 ,50, "Normal", "attaque ultime") # attaque puissante mais peu précise et couteuse en énergie
        soin=Attaque(100,-30,10,"Soin")
        # a continuer
        return [attaque1, attaque2, attaque3, attaque4, attaque5, attaque6, attaque7, attaque8]