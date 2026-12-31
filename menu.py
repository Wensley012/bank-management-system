from banque import Banque
from client import Client 
from compte_bancaire import CompteBancaire
from compte_courant import CompteCourant
from compte_epargne import CompteEpargne
import math



def afficher_menu_principale(message : str ):
    print(F"""
    ========================================
            {message} 
    ========================================
    """)
    

def afficher_menu_principal():
    afficher_menu_principale("BANK MANAGEMENT SYSTEM")
    print("""
      1. Gestion des clients 
      2. Gestion des comptes bancaires 
      3. Transactions bancaires 
      4. Consultation et historique
      5. Statistiques de la banque 
      6. Quitter l'application
    ========================================
    """)

def recuperer_choix(min : int = 1, max : int = 6):
    while True:
        try:
            choix = int(input(F"Veuillez entrer votre choix ({min}-{max}) : "))
            if min <= choix <= max:
                return choix
            else:
                print(f"Choix invalide. Veuillez entrer un nombre entre {min} et {max}.")
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre entier.")

def lancer_application(banque : Banque) -> None:
    while True:
        afficher_menu_principal()

        choix = recuperer_choix()
        match choix:
            case 1:
                menu_gestion_clients(banque)
            case 2:
                menu_gestion_comptes(banque)
            case 3:
                menu_transaction(banque)
            case 4:
                print("Consultation et historique ")
            case 5:
                print("Statistiques de la banque ")
            case 6:
                print("Quitter l'application. Au revoir!")
                break   

def recuperer_texte(message : str )-> str :
    while True :
        nom = input(message).strip() 

        if not nom :
            print("La chaine est vide")
        else :
            return nom 
        

def recuperer_entier_positif(message : str ) -> int:
    while True:
                     
                     try: 
                        identifiant = int(input(message))
               
            
                        if identifiant <= 0 :
                          print("Le nombre doit etre strictement positif")
                        else :
                         break
    
                     except ValueError:
                       print("Veuillez entrer un nombre entier valide ")
    return identifiant

def ajouter_client(banque : Banque) -> None:
        
        nom = recuperer_texte("Entrer le nom du client : ")
        prenom = recuperer_texte("Entrer le prenom du client : ")
        identifiant = recuperer_entier_positif("Entrer l'identifiant du client : ")

        client = Client(identifiant, nom, prenom )

        try:
      
         banque.ajouter_client(client)
         print("Ajout accepté.")

        except (ValueError, TypeError) as erreur:
      
         print(f"Ajout refusé : {erreur}")

def menu_gestion_clients(banque : Banque) -> None:
    while True:

      afficher_menu_principale("GESTION DES CLIENTS")
      print("""
      1. Ajouter un client 
      2. Rechercher un client 
      3. Supprimer un client 
      4. Afficher tous les clients 
      0. Retour au menu principal
    ========================================
    """)
  
    
      choix = recuperer_choix(0, 4)
      match choix:
            case 1:
                ajouter_client(banque)
            case 2:
                rechercher_client(banque)
            case 3:
                supprimer_client(banque)
            case 4:
                banque.afficher_clients()
                
            case 0:
                print("Retour au menu principal")
                break

def rechercher_client(banque : Banque) -> None: 
    identifiant = recuperer_entier_positif("Entrer l'identifiant du client : ")
    client_trouve = banque.rechercher_client(identifiant)

    if client_trouve :
        client_trouve.afficher_comptes()
    else :
        print("Client introuvable ")

def demander_confirmation(message : str )-> bool : 
     confirmation = input(message).strip().lower()
     while True : 
         
         if confirmation == "n" :
             return False 

         if confirmation == "o" :
             return True 
         confirmation = input(F"Erreur : {message} " ).strip().lower()
          
        

def supprimer_client(banque : Banque)-> None:
    identifiant = recuperer_entier_positif("Entrer l'identifiant du client a supprimer : ")

    
    confirmation = demander_confirmation("Confirmer la suppression (o/n) : ")
    if confirmation is True :
       
        try:
            banque.supprimer_client(identifiant)

        except ValueError as erreur:
            print(erreur)

        else:
            print("Opération réussie")

    else :
        print("La suppresion n'a pas ete faite ")
        return 


def recuperer_montant(message : str, minimum : float = 0.0) -> float : 

    while(True) : 
        try :
             
             montant = float(input(F"{message} ({minimum}$ : )"  ))
             if not math.isfinite(montant) :
                 raise ValueError("Nombre invalide")
             
             elif montant < minimum :
                raise ValueError(F"Le montant minimum autorisé est de {minimum:.2f} $")
        
        except ValueError as erreur:
            print(erreur)
            

        else :
            print("montant accepte")
            return montant

def creer_compte(banque: Banque, type_compte )-> None:
    identifiant = recuperer_entier_positif("Entrer votre identifiant : ")

    client_trouve = banque.rechercher_client(identifiant) 

    if client_trouve :
        try :
            numero = recuperer_entier_positif("Entrer le numero du compte : ")
            compte = banque.rechercher_compte(numero)
            if compte :
                raise ValueError("Ce numero de compte est deja assigne et peut pas etre cree ")
            titulaire = (F"{client_trouve.nom} {client_trouve.prenom}")
            Compte = type_compte(numero, titulaire)
            client_trouve.ajouter_compte(Compte)
        except (ValueError, TypeError) as error :
            print(error)
            return 
        
        else :
            print("Compte cree avec succes ")
          
    else :
        print("La banque connait pas ce client ")
        return 

def rechercher_compte(banque: Banque) : 
    numero = recuperer_entier_positif("Entrer votre numero : ")

    try :
        compte = banque.rechercher_compte(numero)
        if compte is None :
            raise ValueError("Compte pas trouve")
      

         
        if isinstance(compte, CompteBancaire):
            print("COMPTE TROUVÉ")
            print()
            print("Numéro :", compte.numero)
            print("Titulaire :", compte.titulaire)
            print(f"Type : {type(compte).__name__}")

            print(f"Solde : {compte.solde:.2f} $")

            if isinstance(compte, CompteEpargne):
                print(f"Taux d'intérêt : {compte.taux_interet:.2%}")
            elif isinstance(compte, CompteCourant):
                print(f"Découvert : {compte.limite_decouvert:.2f} $")
            
    except ValueError as error :
        print(error)
        return 

    
                    
def supprimer_compte(banque : Banque) -> None :
    numero = recuperer_entier_positif("Entrer le numero du compte : ")


    try :
        client = banque.rechercher_proprietaire_compte(numero)
        if client is None:
            raise ValueError("Propriétaire introuvable")
        compte = client.rechercher_compte(numero)


        if compte is None :
            print("Compte introuvable ")
            return 

        if compte.solde == 0:
            confirmation = demander_confirmation("Confirmer la suppression (o/n) : ") 
            if confirmation :
                client.supprimer_compte(numero)
                print("Compte supprime avec succes")
                return 
            else :
                print("Supppression annule ")
                return
        else :
            print("Compte ayant un solde different de 0$ ne peut pas etre supprime ")
    
    except (ValueError, TypeError) as error :
        print(error)


def afficher_comptes_client(banque: Banque) -> None :
    rechercher_client(banque)

def menu_gestion_comptes(banque: Banque) -> None: 
    afficher_menu_principale ("GESTION DES COMPTES BANCAIRES")
    while True :
        print("""
        1. Créer un compte courant
        2. Créer un compte épargne
        3. Rechercher un compte bancaire
        4. Supprimer un compte bancaire
        5. Afficher les comptes d'un client
        0. Retour au menu principal
        ========================================

            """)
        choix = recuperer_choix(0,5)

    
        match choix :
            case 1 :
                creer_compte(banque, CompteCourant)
            case 2 :
                creer_compte(banque, CompteEpargne)
            case 3 : 
                rechercher_compte(banque)
            case 4 :
                supprimer_compte(banque)
            case 5 :
                afficher_comptes_client(banque)
            case 0 : 
                print("Retour au menu principal") 
                break

def effectuer_depot(banque : Banque )-> None:
    numero = recuperer_entier_positif("Entrer le numero du compte : ")
        
    try :
        compte = banque.rechercher_compte(numero)

        if compte is None :
            raise ValueError("Compte introuvable")
            
        montant = recuperer_montant("Entrer le montant : ", minimum = 0.01)

        compte.deposer(montant)

        nouveau_solde = compte.consulter_solde()
            
    except ValueError as error :
        print(error )

    else :
        print("Votre nouveau solde est ", nouveau_solde)
        print("Depot effectuer avec succès")

def effectuer_retrait(banque : Banque) :
    numero = recuperer_entier_positif("Entrer le numero du compte : ")
    try :
            compte = banque.rechercher_compte(numero)
    
            if compte is None :
                raise ValueError("Compte introuvable")
                
            montant = recuperer_montant("Entrer le montant : ", minimum = 0.01)

            compte.retirer(montant)
            nouveau_solde = compte.consulter_solde()

    except (ValueError, TypeError) as error :
        print(error)
    else :
        print("Votre nouveau solde est ", nouveau_solde)
        print("Retrait effectuer avec succès")

def effectuer_transfert(banque : Banque):
    try :
            numero_emetteur = recuperer_entier_positif("Entrer le numero du compte emettteur : ")

            compte_emetteur = banque.rechercher_compte(numero_emetteur)
        
            if compte_emetteur is None :
                raise ValueError("Compte emettteur introuvable")

            numero_destinataire = recuperer_entier_positif("Entrer le numero du compte destinataire ")
            
            compte_destinataire = banque.rechercher_compte(numero_destinataire)

            if compte_destinataire is None :
                raise ValueError("Compte du destinataitre introuvable") 
                    
            montant = recuperer_montant("Entrer le montant : ", minimum = 0.01)


    
            compte_emetteur.transferer(montant, compte_destinataire)

            nouveau_solde = compte_emetteur.consulter_solde()
            new_solde = compte_destinataire.consulter_solde()
    
    except (ValueError, TypeError) as error :
        print(error)

    else :
        afficher_menu_principale("TRANSFERT BANCAIRE")
        print("Numéro du compte émetteur : ", compte_emetteur.numero) 
        print("Numéro du compte destinataire : ", compte_destinataire.numero)
        print("Montant du transfert : ", montant)
        print("Transfert effectué avec succès ! ")
        print()
        print()
        print("Nouveau solde émetteur : ", nouveau_solde, " $")
        print("Nouveau solde destinataire : ", new_solde, " $")


def appliquer_interets(banque : Banque) -> None :
    try :
        numero = recuperer_entier_positif("Entrer le numero du compte : ")
        compte = banque.rechercher_compte(numero)

        if compte is None :
            raise ValueError("Compte introuvable ")

        if not isinstance(compte, CompteEpargne):
            raise ValueError("L'interet ne peut pas etre applique ")

        solde = compte.consulter_solde()

        nouveau_solde,interet_genere = compte.appliquer_interet()
        

    except (ValueError, TypeError) as error :
        print(error)

    else :
        afficher_menu_principale("APPLICATION DES INTÉRÊTS")
        print()
        print()
        print("Numéro du compte : ", compte.numero)
        print()
        print()
        print("Titulaire : ", compte.titulaire)
        print("Type : ", CompteEpargne.__name__)
        print(F"Ancien solde : {solde:.2f} $")
        print(F"Taux d'interet : {compte.taux_interet:.2%}" )
        print("Interet généré",interet_genere, " $")
        print()
        print("Nouveau solde : ", nouveau_solde, " $")
        print()
        print()
        print("Intérêts appliqués avec succès !")

def menu_transaction(banque : Banque):
    while True:
        afficher_menu_principale("TRANSACTIONS BANCAIRES")
        print("""
          1. Effectuer un dépôt
          2. Effectuer un retrait 
          3. Effectuer un transfert 
          4. Appliquer les intérets 
          0. Retour au menu principale 
          ========================================
            """)
        choix = recuperer_choix(0,4)

        match choix :
            case 1 :
                effectuer_depot(banque)
            case 2 :
                effectuer_retrait(banque)
            case 3 :
                effectuer_transfert(banque)
            case 4 :
                appliquer_interets(banque)
            case 0 :
                print("Retour au menu principal")
                break 



        







    
    





        










    







            



        















    
                

        
        


    
        
        
    
    






    
    
    
    

    
        

    
        

    
        

    

    
        

    
        
    
        
        





    


    

    
        




        
        
        



    



        


        
    




    
    
        

    
        
    
        


    
        
     
        
    
        
    
    




    





    
    

    






    
    









