# -*- coding: utf-8 -*-
"""
Created on Mon Nov 24 18:28:54 2025

@author: Arthur
"""

from Objet import Objet

class StockObjet:
    def __init__(self):
        bouclier = Objet("Bouclier", type_objet="protection", utilisation=3)
        epee = Objet("Épée", puissance=15, precision=85, utilisation=3, type_objet="attaque")
        potion = Objet("Potion", soin=15, utilisation=3, type_objet="soin")
        explosion = Objet("Explosion", puissance=50, precision=70, utilisation=1, type_objet="attaque")
        self.liste_objets = [bouclier, epee, potion, explosion]

    def __str__(self):
        s = ""
        for i, obj in enumerate(self.liste_objets):
            s += f"{i} - {obj}\n"
        return s

    def get_objet(self, index):
        if index < 0 or index >= len(self.liste_objets):
            return None
        return self.liste_objets[index]
