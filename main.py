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