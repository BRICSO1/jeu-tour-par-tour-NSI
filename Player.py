# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 09:47:00 2025

@author: Arthur
"""

class Player :
    def __init__(self,nom:str, classePerso: object):
        self.nom=nom # Nom du joueur
        self.vie=100 # Vie du joueur
        self.energie=100 # Energie du joueur (sera utilisée pour les attaques et les sorts)
        self.alive=True # Statut du joueur (True = vivant, False = mort)
        self.attaques=[] # Liste des attaques du joueur
        self.attaquesAdversse=[] # Liste des attaques de l'adversaire 
        self.classePerso=classePerso # Objet de la classe Perso associé au joueur
    def blesser(self,nb_attaques):
        # Vérification si le joueur a assez d'énergie pour utiliser l'attaque choisie
        if self.energie>=self.attaques[nb_attaques].get_cout():
            a=1
            # diminution des dégats sur l'adversaire si l'élément du l'adversaire est le même que celui de l'attaque utilisée
            if self.classePerso.get_element()==self.attaques[[-1]]:
                a=0.8
            if self.vie>0:
                self.vie=self.vie-(self.attaques[nb_attaques].get_puissance()*a)
            if self.vie==0:
                self.alive=False
        else : 
            print(' Vous n\'avez pas assez d\'energie pour utiliser cette attaque.')
    def soigner(self):
        if self.alive is True:
            self.vie=self.vie+1
    def is_alive (self):
        return self.alive
    # getters
    def get_vie(self):
        return self.vie
    def get_nom(self):
        return self.nom
    def get_energie(self):
        return self.energie
    def get_perso(self):
        return self.classePerso
    def get_attaques(self):
        return self.attaques
    def set_class(self, classe:object):
        self.classePerso=classe
        


    def ajout_attaque_joueur(self,):
        self.attaques.append(self.classePerso.get_liste_attaques())
    def ajout_attaque (self):
        pass
