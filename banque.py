from client import Client
from datetime import datetime
from compte_bancaire import CompteBancaire
from compte_epargne import CompteEpargne
from compte_courant import CompteCourant 
import math 

class Banque:
    def __init__(self , nom : str , clients : list = None ):
        self.nom = nom
        self.clients = clients if clients is not None else []

    def ajouter_client(self, client):
        
        if not isinstance(client, Client) :
            raise TypeError("Ce client ne fait partie de la classe Client")

        
        
        for c in self.clients:
                if c.identifiant == client.identifiant:
                    raise ValueError("Ne peux pas ajouter un meme client deux fois ")
                    
                
        self.clients.append(client)
        print("Votre client a ete ajoute avec succes")
        
        return True 

    def rechercher_client(self, identifiant) :
         for c in self.clients :
              if c.identifiant == identifiant :
                     return c

         print("Ce numero de compte n'existe pas ")
         return None

    def supprimer_client(self, identifiant):

         search = self.rechercher_client(identifiant)

         if search is None :
              raise ValueError("Ce client n'existe pas dans la banque")

         if len(search.compte) == 0 :
                self.clients.remove(search)
                print("Client supprime avec succes")
         else :
              raise ValueError("Ce client possede encore des comptes dans la banque. Il ne peut pas etre supprime")   

    def rechercher_compte(self, numero):
         for client in self.clients :
              for compte in client.compte :
                     if compte.numero == numero :
                          return compte
                          
                   
         return None

    def capital_total(self):
         total = 0.00
         for client in self.clients :
                total += client.solde_total()
              
         return total

    def client_le_plus_riche(self):
            if not self.clients:
                return None
            
            richest_client = self.clients[0]
            maximum = richest_client.solde_total()

            for client in self.clients[1:]:
                 argent = client.solde_total()
                 if argent > maximum:
                      maximum = argent 
                      richest_client = client
            return richest_client
    
    def afficher_clients(self):
         if len(self.clients) == 0 :
            print("Aucun client dans la banque")
            
         print("========== ", self.nom, " ==========")
                 
         
         
         for client in self.clients : 
              client.afficher_comptes()

         print("========== STATISTIQUES ==========")
         print("Nombre de clients : ", len(self.clients))
         print(F"Capital total de la banque : {self.capital_total():.2f} $")
         richest_client = self.client_le_plus_riche()
         if richest_client is not None:
              print("Client le plus riche : ", richest_client.nom, " " , richest_client.prenom)
              print(F"Fortune totale : {richest_client.solde_total():.2f} $")

         return None

    def rechercher_proprietaire_compte(self, numero: int) -> Client | None:
         for client in self.clients :
              for compte in client.compte :
                   if compte.numero == numero :
                        return client 
                   
         return None 

    def nombre_comptes_total(self) -> int :
     somme = 0
     for client in self.clients :
                somme += len(client.compte)
     return somme 

    def nombre_comptes_courants(self) -> int :
     compteur = 0
     for client in self.clients :
          for compte in client.compte : 
            if isinstance(compte, CompteCourant) :
               compteur += 1 
     return compteur 

     
    def nombre_comptes_epargne(self) -> int :
     compteur = 0
     for client in self.clients :
          for compte in client.compte :
            if isinstance(compte, CompteEpargne ) :
               compteur += 1 
     return compteur 

    def solde_moyen_par_compte(self) -> float :
          
     capital_total = self.capital_total()
     nombre_compte = self.nombre_comptes_total()
     if nombre_compte == 0 :
        return 0.00
     else :
        solde_moyen_compte = capital_total / nombre_compte
        return solde_moyen_compte

    def solde_moyen_par_client(self) -> float:
     capital_total = self.capital_total()
     nombre_client = len(self.clients)
     if nombre_client == 0 :
        return 0.00
     else :
        solde_moyen_client = capital_total / nombre_client
        return solde_moyen_client

    def comptes_a_decouvert(self) -> list[CompteBancaire]:
        compte_decouvert = [] 
        for client in self.clients :
            for compte in client.compte :
                if compte.solde < 0 : 
                    compte_decouvert.append(compte)
        return compte_decouvert
        
    def pourcentage_comptes_courants(self) -> float:
        compte_courant = self.nombre_comptes_courants()
        nbre_compte_total = self.nombre_comptes_total()
        if nbre_compte_total == 0 :
            return 0.0
        percent_comptes_courants = (compte_courant / nbre_compte_total) * 100 
        return percent_comptes_courants

    def pourcentage_comptes_epargne(self) -> float:
        compte_epargne = self.nombre_comptes_epargne()
        nbre_compte_total = self.nombre_comptes_total()
        if nbre_compte_total == 0 :
            return 0.0
        percent_comptes_epargne = (compte_epargne / nbre_compte_total) * 100 
        return percent_comptes_epargne
    
    



    
    






     
     
               
         

       

                
         
         
         

    

        
        

              
         