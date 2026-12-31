from datetime import datetime


class CompteBancaire: 
    nombre_comptes : int = 0
    def __init__(self, numero : int, titulaire :str  , solde : float = 0.0 , historique : list = None):
        if solde < 0 :
             raise ValueError("Le solde initial ne peut pas etre negatif") 
        
        self.numero = numero 
        self.titulaire = titulaire
        self.solde = solde
        self.historique = historique if historique is not None else []
        CompteBancaire.nombre_comptes += 1

    def deposer(self, montant : float):
        if montant > 0 :
            self.solde = self.solde + montant 
            date = datetime.now()
            self.historique.append(["depot de ", montant, "effectue le ", date.strftime("%d/%m/%Y %H:%M:%S")])

        else :
            date = datetime.now()
            self.historique.append(["depot de ", montant, "refuse le ", date.strftime("%d/%m/%Y %H:%M:%S")])
            raise ValueError("le montant ne peut pas etre negatif")


    def retirer(self, montant : float):
          if montant > 0 and montant <= self.solde :
              date = datetime.now()
              self.solde -= montant 
              self.historique.append(["retrait de ", montant, "effectue le ", date.strftime("%d/%m/%Y %H:%M:%S")])
          else :
                date = datetime.now()
                self.historique.append(["retrait de ", montant, "refuse le ", date.strftime("%d/%m/%Y %H:%M:%S")])
                raise ValueError("le montant ne peut pas etre negatif ou superieur au solde")

    def consulter_solde(self):
         return self.solde

    def transferer(self, montant : float , compte_destinataire):
         if  not isinstance(compte_destinataire, CompteBancaire ) :
              raise TypeError("Le compte destinataire doit etre une instance de la classe CompteBancaire")
         if compte_destinataire == self :
                raise ValueError("Le compte destinataire ne peut pas etre le meme que le compte emetteur")
         if montant > 0 and montant <= self.solde :
                self.solde -= montant 
                compte_destinataire.solde += montant 
                date = datetime.now()
                self.historique.append(["transfert de ", montant, "effectue le ", date.strftime("%d/%m/%Y %H:%M:%S")])
     
                compte_destinataire.historique.append(["reception de ", montant, "effectue le ", date.strftime("%d/%m/%Y %H:%M:%S")])

         elif montant <= 0 : 
              if montant < 0 :
                   
                   date = datetime.now()
                   self.historique.append(["transfert de ", montant, "refuse le ", date.strftime("%d/%m/%Y %H:%M:%S")])
                   raise ValueError("le montant ne peut pas etre negatif")
              else :
                   date = datetime.now()
                   self.historique.append(["transfert de ", montant, "refuse le ", date.strftime("%d/%m/%Y %H:%M:%S")])
                   raise ValueError("le montant ne peut pas etre nul")
         else :
                date = datetime.now()
                self.historique.append(["transfert de ", montant, "refuse le ", date.strftime("%d/%m/%Y %H:%M:%S")])
                raise ValueError("le montant ne peut pas etre superieur au solde")

    def afficher_historique(self):
         print("Historique des operations du compte ", self.numero, " : ") 
         for operation in self.historique:
              print(operation)

    def __eq__(self, other):
            if not isinstance(other, CompteBancaire):
                return NotImplemented
            return self.numero == other.numero 

    def __repr__(self):
            return f"CompteBancaire(numero={self.numero}, titulaire='{self.titulaire}', solde={self.solde})"
    





       