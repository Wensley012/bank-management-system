from client import Client
from datetime import datetime
from compte_bancaire import CompteBancaire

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

    def rechercher_client(self, numero) :
         for c in self.clients :
              if c.identifiant == numero :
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
              
         

       

                
         
         
         

    

        
        

              
         