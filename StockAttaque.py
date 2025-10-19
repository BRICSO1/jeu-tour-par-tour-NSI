class Attaque :
    def __init__(self,precision, puissance, cout, element):
        self.precision=precision
        self.puissance=puissance
        self.cout=cout
        self.element=element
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