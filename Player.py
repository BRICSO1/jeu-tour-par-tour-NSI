# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 09:47:00 2025

@author: Arthur
"""
from StockObjet import StockObjet
from random import randint
class Player:
    def __init__(self, nom, classePerso):
        self.nom = nom
        self.classePerso = classePerso
        self.vie = 100
        self.energie = 100
        self.alive = True
        self.attaques = self.classePerso.get_liste_attaques()

        # Protection (0 = aucune, 0.5 = 50% dégâts réduits)
        self.protection = 0

        # Tous les joueurs ont tous les objets
        self.objets = StockObjet().liste_objets

    def blesser(self, attaque):
        """
        inflige des dégâts à ce joueur avec un objet ou une attaque
        """
        if self.energie < attaque.get_cout_attaque():
            print(f"{self.nom} n'a pas assez d'énergie pour utiliser {attaque.get_nom()} !")
            return # rien
        self.energie -= attaque.get_cout_attaque()
        degats = attaque.get_puissance()
        a=randint(1,attaque.get_precision())
        if attaque.get_element()=='Soin':
            self.vie+=degats
        
        elif a< (attaque.get_precision()* (5/100)) :
            print('Echec critique, pas de dégâts')
        elif a>(attaque.get_precision()* (95/100) : 
            print('Réussite critique, dégâts doublé')
            degats*=2    
            degats *= (1 - self.protection)
            self.vie -= degats
        else : 
            degats *= (1 - self.protection)
            self.vie -= degats
        # Application de la protection
        degats *= (1 - self.protection)
        # Mise à jour de la vie
        
        if self.vie <= 0:
            self.vie = 0
            self.alive = False

        # Protection utilisée → réinitialiser
        self.protection = 0
        if attaque.get_element()=='Soin':
            print('Le joueur a reçu', -degats, ' soin')
        else :
            print("Le joueur a reçu ", degats , " dégats")
    def utiliser_objet(self, index):
        if index < 0 or index >= len(self.objets):
            print("Objet invalide")
            return

        objet = self.objets[index]
        if objet.utilisation_restante <= 0:
            print(f"L'objet {objet.nom} n'a plus d'utilisations !")
            return

        objet.utiliser()

        if objet.get_type() == "soin":
            self.vie += objet.get_soin()
            print(f"{self.nom} utilise {objet.nom} et récupère {objet.get_soin()} PV !")
        elif objet.get_type() == "protection":
            self.protection = 0.5
            print(f"{self.nom} utilise {objet.nom} et se protège contre 50% des dégâts du prochain tour !")
        elif objet.get_type() == "attaque":
            return objet

    def is_alive(self):
        return self.alive

    # Getters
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

    def set_class(self, classe: object):
        self.classePerso = classe
