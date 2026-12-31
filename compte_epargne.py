from compte_bancaire import CompteBancaire
from datetime import datetime

class CompteEpargne(CompteBancaire):
    def __init__(self, numero : int , titulaire : str , solde : float = 0.0 , historique : list = None , taux_interet : float = 0.03):
        if taux_interet < 0 :
            raise ValueError("Le taux d'interet ne peut pas etre negatif")
        super().__init__(numero, titulaire, solde, historique)
        self.taux_interet = taux_interet

    def appliquer_interet(self) -> tuple[float, float]:
        """
        Applique les intérêts et retourne (nouveau_solde, interet).
        """ 
        if self.taux_interet < 0 :
            raise ValueError("Le taux d'interet ne peut pas etre negatif")
        interet = self.solde * self.taux_interet
        new_solde = self.solde + interet
        self.solde = new_solde

        date = datetime.now()
        self.historique.append(["interet applique de ", interet, "effectue le ", date.strftime("%d/%m/%Y %H:%M:%S")])
        
        return (new_solde,interet)




      