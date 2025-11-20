# Cree par Ambre Serafin, le 03/11/2025 en Python 3.7
class Objet :
    def __init__(self,precision, puissance, utilisation, soin,objet):
        '''
        Classe Attaque
        permet de stocker les informations d'un objet
        :parametre precision: Precision de l'attaque de l'objet (int)
        :parametre puissance: Puissance de l'attaque de l'objet (int)
        :parametre utilisation: Le nombre d'utilisation maximum de l'objet(int)
        :parametre soin: L'energie apporte par l'objet (int)
        :parametre objet: le nom de l'objet(str)
        :self.objet: liste des objet prÃ©dÃ©finies
        :return: None
        '''
        self.precision=precision
        self.puissance=puissance
        self.utilisation = utilisation
        self.soin=soin
        self.objet=objet
        self.objet=self.stockObjet()

    def get_precision(self):
        return self.precision
    def get_puissance(self):
        return self.puissance
    def get_utilisation(self):
        return self.utilisation
    def get_soin(self):
        return self.soin
    def get_objet(self):
        return self.objet

    def set_precision(self,precision):
        self.precision=precision
    def set_puissance(self,puissance):
        self.puissance=puissance
    def set_utilisation(self,utilisation):
        self.utilisation=utilisation
    def set_soin(self,soin):
        self.soin=soin
    def set_objet(self, objet):
        self.obet = objet
    def stockObjet(self):
        '''
        Fonction qui stocke et cree les attaques predefinies
        '''
        objet1=Objet(90, 95, 3, 0 , "Bouclier")
        objet2=Objet(85, 15, 3, 0, "Epee")
        objet3=Objet(100, 0, 3, 15 , "Potion")
        objet4=Objet(70, 50, 2, 0, "Explosion")

        # a continuer
        return [objet1, objet2, objet3, objet4]