from compte_bancaire import CompteBancaire

class Client :
    def __init__(self, identifiant : int , nom : str , prenom : str , compte : list = None ):
        self.identifiant = identifiant
        self.nom = nom 
        self.prenom = prenom 
        self.compte = compte if compte is not None else []

    def ajouter_compte(self, compte):
        if not isinstance(compte, CompteBancaire) :
            raise TypeError("Ce compte ne fait partie de la classe CompteBancaire")
        
        if compte in self.compte:
                raise ValueError("Ne peux pas ajouter un meme compte deux fois ")


        self.compte.append(compte)
        print("Votre compte a ete ajoute avec succes")

    def rechercher_compte(self, numero):
         for number in self.compte : 
              if number.numero == numero :
                   return number
         
         
         print("vous n'avez aucun compte avec ce numero")
         return None   

    def supprimer_compte(self, numero):
         
         search = self.rechercher_compte(numero)

         if search is None :
              print("Compte pas trouve ")
              return

         if search.solde == 0 :
            self.compte.remove(search)
            print("Compte supprime")
              
         else : 
              print("ne peut pas etre supprime.")

    def solde_total(self):
         total = 0
         for compte in self.compte :
              total += compte.solde 
         return total

    def afficher_comptes(self):
         print("Client : ", self.nom, self.prenom)
         print("identifiant : ", self.identifiant)
         print("========== COMPTES ==========")

         for compte in self.compte :
              print(F"Compte  {compte.numero}  : {compte.solde:.2F}  $")
         
         resultat = self.solde_total()
         print()
         print()

         print("Nombres de comptes : ", len(self.compte))
         print(F"Solde total : {resultat:.2f} $")

    def __eq__(self, other ):
         if not isinstance(other, Client):
              return NotImplemented
         return self.identifiant == other.identifiant 
         
   
             
              
         
              
             
              
              


  
    
