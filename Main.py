from Player import *
from random import randint
def tour (classPlayer1,classPlayer2):
	a=input('attaque : 1, soin :2 ')
	if a=='1':
		classPlayer2.blesser()
		print('il reste ',classPlayer2.vie(),' a l\' autre joueur')
	elif a=='2':
		if classPlayer1.get_vie()>=5:
			print('vous ne pouvez pas vous soigner, vous avez deja 5 vies')
		else:
			classPlayer1.soigner()
			print('il vous reste',classPlayer1.get_energie())
	else:
		print('choix incorrect')


a=input('Entrez le nom du joueur 1 : ')
joueur1=Player(a)
b=input('Entrez le nom du joueur 2 : ')
joueur2=Player(b)
print(joueur1.get_nom())
print(joueur1.get_vie())
print(joueur2.get_nom())
print(joueur2.get_vie())
debut=randint(0,1)

while joueur1.is_alive() and joueur2.is_alive():
	if debut%2==0:
		print(joueur1.get_nom())
		print('')
		tour(joueur1,joueur2)
	else :
		print(joueur2.get_nom())
		print('')
		tour(joueur2,joueur1)
	debut=debut+1