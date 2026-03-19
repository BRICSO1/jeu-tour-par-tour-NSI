# -*- coding: utf-8 -*-
"""
Created on Sun Nov 23 10:40:32 2025

@author: Arthur
"""
from Attaque import Attaque

class Stock_Attaque:
    def __init__(self):
        # Attaques prédéfinies
        attaque_debug = Attaque(0, 0, 0, "debug", "Normal")

        attaque1 = Attaque(90, 20, 10, "Boule de feu", "Feu")
        attaque2 = Attaque(80, 25, 15, "Jet d'eau", "Eau")
        attaque3 = Attaque(85, 15, 5, "Coup de poing terreux", "Terre")
        attaque4 = Attaque(95, 10, 5, "Coup de vent", "Air")
        attaque5 = Attaque(70, 30, 20, "Éclair", "Electrique")
        attaque6 = Attaque(100, 5, 2, "Coup de base", "Normal")
        attaque7 = Attaque(10, 100, 50, "Attaque ultime", "Normal")
        soin = Attaque(100, -30, 10, "Soin", "Soin")

        self.liste_attaque = [attaque1, attaque2, attaque3, attaque4,attaque5, attaque6, attaque7, soin,attaque_debug]

    def __str__(self):
        s = ""
        for i, attaque in self.liste_attaque:
            s += f"{i} - {attaque}\n"
        return s

    # GETTERS
    def get_cout_attaque(self, nb):
        return self.liste_attaque[nb].get_cout_attaque()

    def get_precision(self, nb):
        return self.liste_attaque[nb].get_precision()

    def get_puissance(self, nb):
        return self.liste_attaque[nb].get_puissance()

    def get_element(self, nb):
        return self.liste_attaque[nb].get_element()
