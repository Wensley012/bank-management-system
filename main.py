from compte_bancaire import CompteBancaire

c1 = CompteBancaire(1001, "David", 1000)
c2 = CompteBancaire(1002, "Sarah", 500)

c1.deposer(200)
c1.retirer(100)
c1.transferer(300, c2)

print(c1.consulter_solde())
print(c2.consulter_solde())
print(CompteBancaire.nombre_comptes)

c1.afficher_historique()
c2.afficher_historique()


from compte_bancaire import CompteBancaire
from client import Client

c1 = CompteBancaire(1001, "David Dupont", 1000)
c2 = CompteBancaire(1002, "David Dupont", 500)
c3 = CompteBancaire(1003, "David Dupont", 0)

client1 = Client(101, "Dupont", "David")

client1.ajouter_compte(c1)
client1.ajouter_compte(c2)
client1.ajouter_compte(c3)

client1.afficher_comptes()

print(client1.rechercher_compte(1002))

client1.supprimer_compte(1001)
client1.supprimer_compte(1003)

client1.afficher_comptes()

from compte_epargne import CompteEpargne

e1 = CompteEpargne(2001, "David Dupont", 1000)

print(e1.consulter_solde())

e1.appliquer_interet()
print(e1.consulter_solde())

e1.deposer(500)
print(e1.consulter_solde())

e1.retirer(200)
print(e1.consulter_solde())

e1.appliquer_interet()
print(e1.consulter_solde())

e1.afficher_historique()

from compte_courant import CompteCourant

print("========== TEST COMPTE COURANT ==========")

cc1 = CompteCourant(3001, "David Dupont", 1000)

print(cc1.consulter_solde())

cc1.retirer(800)
print(cc1.consulter_solde())

cc1.retirer(500)
print(cc1.consulter_solde())

cc1.retirer(200)
print(cc1.consulter_solde())

cc1.retirer(100)
print(cc1.consulter_solde())

cc1.deposer(700)
print(cc1.consulter_solde())

cc1.afficher_historique()