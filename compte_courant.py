from compte_bancaire import CompteBancaire
from datetime import datetime

class CompteCourant(CompteBancaire):
    def __init__(self, numero : int , titulaire : str , solde : float = 0.0 , historique : list = None , limite_decouvert : float = 500.0) :
        if limite_decouvert < 0 :
            raise ValueError("La limite de decouvert ne peut pas etre negatif ")
        super().__init__(numero, titulaire, solde, historique)
        self.limite_decouvert = limite_decouvert

    def retirer(self, montant):
        if montant <= 0 : 
            self.historique.append(["retrait de ", montant, "refuse le ", datetime.now().strftime("%d/%m/%Y %H:%M:%S")])
            raise ValueError("Le montant ne peut pas etre negatif / zero ")
        
        if (self.solde - montant) >= -self.limite_decouvert :
            self.solde -= montant
            date = datetime.now()
            self.historique.append(["retrait de ", montant, "effectue le ", date.strftime("%d/%m/%Y %H:%M:%S")])

        else :
            date = datetime.now()
            self.historique.append(["retrait de ", montant, "refuse le ", date.strftime("%d/%m/%Y %H:%M:%S")])
            raise ValueError("Le retrait ne peut pas etre effectue car il depasse la limite de decouvert")
            

