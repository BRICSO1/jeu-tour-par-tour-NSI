# Cree par Ambre Serafin, le 03/11/2025 en Python 3.7
class Objet:
    def __init__(self, nom, puissance=0, precision=100, utilisation=1, soin=0, type_objet="attaque"):
        """
        Classe Attaque
        permet de stocker les informations d'un objet
        :

        """
        self.nom = nom
        self.puissance = puissance
        self.precision = precision
        self.utilisation_max = utilisation
        self.utilisation_restante = utilisation
        self.soin = soin
        self.type_objet = type_objet

    def utiliser(self):
        if self.utilisation_restante > 0:
            self.utilisation_restante -= 1
            return True
        else:
            print(f"L'objet {self.nom} n'a plus d'utilisations !")
            return False

    # getters
    def get_nom(self):
        return self.nom

    def get_type(self):
        return self.type_objet

    def get_puissance(self):
        return self.puissance

    def get_precision(self):
        return self.precision

    def get_soin(self):
        return self.soin

    def get_utilisations_restantes(self):
        return self.utilisation_restante

    def __str__(self):
        return f"{self.nom} (Type: {self.type_objet}, Puissance: {self.puissance}, Soin: {self.soin}, Utilisations restantes: {self.utilisation_restante})"
