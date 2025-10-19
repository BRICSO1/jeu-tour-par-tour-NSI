class Player :
    def __init__(self,nom):
       self.nom=nom
       self.vie=3
       self.energie=100
       self.alive=True
       self.attaques=[]
    def blesser(self):
        if self.vie>0:
            self.vie=self.vie-1
        if self.vie==0:
            self.alive=False
    def soigner(self):
        if self.alive==True:
            self.vie=self.vie+1
    def is_alive (self):
        return self.alive
    def get_vie(self):
        return self.vie
    def get_nom(self):
        return self.nom
    def get_energie(self):
        return self.energie
    def ajouter_attaque (self,attaque):
        if len(self.attaque)>4:
            print('vous avez trop d\'attaque ')
        else :
            self.attaques.append(attaque)

# assertion
mario = Player("Mario")
assert(mario.get_nom() == "Mario")
assert(mario.get_vie() == 3)
mario.soigner()
assert(mario.get_vie() == 4)
for i in range(3) :
 mario.blesser()
assert(mario.is_alive() == True)
mario.blesser()
assert(mario.is_alive() == False)
mario.soigner()
assert(mario.is_alive() == False)
assert(mario.get_vie() == 0)
