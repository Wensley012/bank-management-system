from banque import Banque
from client import Client 

def afficher_menu_principale(message ):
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

def lancer_application(bank : Banque) -> None:
    while True:
        afficher_menu_principal()

        choix = recuperer_choix()
        match choix:
            case 1:
                menu_gestion_clients(bank)
            case 2:
                print("Gestion des comptes bancaires")
            case 3:
                print("Transactions bancaires")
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
                          print("L'identifiant doit etre positif")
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

        

    





    
    

    






    
    









