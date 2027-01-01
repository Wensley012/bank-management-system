"""Interface terminal du Bank Management System.

Ce module gère les menus, les saisies et la présentation des résultats.
Les opérations et calculs métier sont délégués aux classes bancaires.
La persistance des données n’est pas encore implémentée.
"""

from banque import Banque
from client import Client 
from compte_bancaire import CompteBancaire
from compte_courant import CompteCourant
from compte_epargne import CompteEpargne
import math




# ======================================================================
# AFFICHAGE ET NAVIGATION PRINCIPALE
# ======================================================================

def afficher_menu_principale(message : str ):
    """Affiche un en-tête encadré pour une rubrique.

    Args:
        message: Titre à afficher.
    """
    print(F"""
    ========================================
            {message} 
    ========================================
    """)
    

def afficher_menu_principal():
    """Affiche les six options du menu principal.
    """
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
    """Demande un choix entier jusqu’à obtenir une valeur dans les bornes inclusives.

    Args:
        min: Borne inférieure autorisée.
        max: Borne supérieure autorisée.

    Returns:
        Choix entier validé.
    """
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
    """Pilote la boucle principale et dirige les choix vers les sous-menus.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    while True:
        afficher_menu_principal()

        # Lire le choix puis distribuer l’action à la fonction correspondante.
        choix = recuperer_choix()
        match choix:
            case 1:
                menu_gestion_clients(banque)
            case 2:
                menu_gestion_comptes(banque)
            case 3:
                menu_transaction(banque)
            case 4:
                menu_consultation(banque)
            case 5:
                menu_statistique(banque)
            case 6:
                # Sortir de la boucle principale pour terminer la session.
                print("Quitter l'application. Au revoir!")
                break   


# ======================================================================
# SAISIE ET VALIDATION
# ======================================================================

def recuperer_texte(message : str )-> str :
    """Demande un texte non vide après suppression des espaces aux extrémités.

    Args:
        message: Invite de saisie.

    Returns:
        Texte non vide.
    """
    while True :
        nom = input(message).strip() 

        # Une chaîne vide ne constitue pas une saisie valide.
        if not nom :
            print("La chaine est vide")
        else :
            return nom 
        

def recuperer_entier_positif(message : str ) -> int:
    """Demande un entier strictement positif et répète la saisie en cas d’erreur.

    Args:
        message: Invite de saisie.

    Returns:
        Entier strictement positif.
    """
    while True:
                     
                     try: 
                        identifiant = int(input(message))
               
            
                        # Refuser zéro et les entiers négatifs.
                        if identifiant <= 0 :
                          print("Le nombre doit etre strictement positif")
                        else :
                         break
    
                     except ValueError:
                       print("Veuillez entrer un nombre entier valide ")
    return identifiant


# ======================================================================
# GESTION DES CLIENTS
# ======================================================================

def ajouter_client(banque : Banque) -> None:
        
        """Collecte les informations du client et délègue son ajout à la banque.

        Args:
            banque: Instance de Banque utilisée pendant la session.
        """
        nom = recuperer_texte("Entrer le nom du client : ")
        prenom = recuperer_texte("Entrer le prenom du client : ")
        identifiant = recuperer_entier_positif("Entrer l'identifiant du client : ")

        client = Client(identifiant, nom, prenom )

        try:
      
         # Déléguer la validation métier et l’ajout à la banque.
         banque.ajouter_client(client)
         print("Ajout accepté.")

        except (ValueError, TypeError) as erreur:
      
         print(f"Ajout refusé : {erreur}")

def menu_gestion_clients(banque : Banque) -> None:
    """Présente les opérations de gestion des clients jusqu’au choix de retour.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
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
  
    
      # Limiter les choix aux options de ce sous-menu.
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
    """Recherche un client par identifiant et affiche ses comptes s’il existe.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    identifiant = recuperer_entier_positif("Entrer l'identifiant du client : ")
    client_trouve = banque.rechercher_client(identifiant)

    if client_trouve :
        client_trouve.afficher_comptes()
    else :
        print("Client introuvable ")

def demander_confirmation(message : str )-> bool : 
     """Demande une confirmation en acceptant uniquement o ou n.

     Args:
         message: Question à présenter.

     Returns:
         True pour oui, False pour non.
     """
     confirmation = input(message).strip().lower()
     while True : 
         
         if confirmation == "n" :
             return False 

         if confirmation == "o" :
             return True 
         confirmation = input(F"Erreur : {message} " ).strip().lower()
          
        

def supprimer_client(banque : Banque)-> None:
    """Demande une confirmation puis délègue la suppression du client à la banque.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    identifiant = recuperer_entier_positif("Entrer l'identifiant du client a supprimer : ")

    
    # Demander une confirmation avant toute suppression.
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



# ======================================================================
# VALIDATION DES MONTANTS
# ======================================================================

def recuperer_montant(message : str, minimum : float = 0.0) -> float : 

    """Demande un montant fini et supérieur ou égal au minimum autorisé.

    Args:
        message: Invite de saisie.
        minimum: Montant minimal inclusif.

    Returns:
        Montant validé sous forme de float.
    """
    while(True) : 
        try :
             
             montant = float(input(F"{message} ( minimum {minimum}$ ) : "  ))
             # Refuser NaN et les valeurs infinies avant de vérifier le minimum.
             if not math.isfinite(montant) :
                 raise ValueError("Nombre invalide")
             
             elif montant < minimum :
                raise ValueError(F"Le montant minimum autorisé est de {minimum:.2f} $")
        
        except ValueError as erreur:
            print(erreur)
            

        else :
            print("montant accepte")
            return montant


# ======================================================================
# GESTION DES COMPTES
# ======================================================================

def creer_compte(banque: Banque, type_compte )-> None:
    """Crée un compte de la classe demandée pour un client existant, avec un numéro unique.

    Args:
        banque: Instance de Banque utilisée pendant la session.
        type_compte: Classe du compte à instancier, par exemple CompteCourant ou CompteEpargne.
    """
    identifiant = recuperer_entier_positif("Entrer votre identifiant : ")

    client_trouve = banque.rechercher_client(identifiant) 

    if client_trouve :
        try :
            numero = recuperer_entier_positif("Entrer le numero du compte : ")
            # Vérifier l’unicité du numéro à l’échelle de la banque.
            compte = banque.rechercher_compte(numero)
            if compte :
                raise ValueError("Ce numero de compte est deja assigne et peut pas etre cree ")
            titulaire = (F"{client_trouve.nom} {client_trouve.prenom}")
            # Instancier la classe reçue en paramètre (courant ou épargne).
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
    """Recherche un compte par numéro et affiche ses informations et paramètres spécifiques.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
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

            # Afficher les attributs propres aux sous-classes.
            if isinstance(compte, CompteEpargne):
                print(f"Taux d'intérêt : {compte.taux_interet:.2%}")
            elif isinstance(compte, CompteCourant):
                print(f"Découvert : {compte.limite_decouvert:.2f} $")
            
    except ValueError as error :
        print(error)
        return 

    
                    
def supprimer_compte(banque : Banque) -> None :
    """Recherche le propriétaire et demande confirmation avant de supprimer un compte au solde nul.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    numero = recuperer_entier_positif("Entrer le numero du compte : ")


    try :
        # Retrouver le client propriétaire avant de retirer le compte de sa liste.
        client = banque.rechercher_proprietaire_compte(numero)
        if client is None:
            raise ValueError("Propriétaire introuvable")
        compte = client.rechercher_compte(numero)


        if compte is None :
            print("Compte introuvable ")
            return 

        # Un compte ne peut être supprimé que si son solde est nul.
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
    """Réutilise la recherche de client pour afficher ses comptes.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    rechercher_client(banque)

def menu_gestion_comptes(banque: Banque) -> None: 
    """Présente les opérations de gestion des comptes jusqu’au choix de retour.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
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


# ======================================================================
# TRANSACTIONS BANCAIRES
# ======================================================================

def effectuer_depot(banque : Banque )-> None:
    """Recherche le compte, demande le montant et délègue le dépôt au compte.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    numero = recuperer_entier_positif("Entrer le numero du compte : ")
        
    try :
        compte = banque.rechercher_compte(numero)

        if compte is None :
            raise ValueError("Compte introuvable")
            
        montant = recuperer_montant("Entrer le montant : ", minimum = 0.01)

        # Le compte effectue lui-même la transaction et la validation métier.
        compte.deposer(montant)

        nouveau_solde = compte.consulter_solde()
            
    except ValueError as error :
        print(error )

    else :
        print("Votre nouveau solde est ", nouveau_solde)
        print("Depot effectuer avec succès")

def effectuer_retrait(banque : Banque) :
    """Recherche le compte et délègue le retrait en affichant le résultat ou le refus.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    numero = recuperer_entier_positif("Entrer le numero du compte : ")
    try :
            compte = banque.rechercher_compte(numero)
    
            if compte is None :
                raise ValueError("Compte introuvable")
                
            montant = recuperer_montant("Entrer le montant : ", minimum = 0.01)

            # La méthode de retrait applicable dépend du type réel du compte.
            compte.retirer(montant)
            nouveau_solde = compte.consulter_solde()

    except (ValueError, TypeError) as error :
        print(error)
    else :
        print(F"Votre nouveau solde est {nouveau_solde:.2f} $ ")
        print("Retrait effectuer avec succès")

def effectuer_transfert(banque : Banque):
    """Recherche les deux comptes, délègue le transfert et affiche les soldes résultants.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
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


    
            # Déléguer le transfert au compte émetteur.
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
    """Applique les intérêts à un compte épargne et affiche le détail du calcul.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    try :
        numero = recuperer_entier_positif("Entrer le numero du compte : ")
        compte = banque.rechercher_compte(numero)

        if compte is None :
            raise ValueError("Compte introuvable ")

        # Les intérêts sont réservés aux comptes épargne.
        if not isinstance(compte, CompteEpargne):
            raise ValueError("L'interet ne peut pas etre applique ")

        solde = compte.consulter_solde()

        # Décomposer le tuple retourné en solde et intérêts générés.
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
        print(F"Interet généré {interet_genere:.2f} $")
        print()
        print(F"Nouveau solde : {nouveau_solde:.2f} $")
        print()
        print()
        print("Intérêts appliqués avec succès !")

def menu_transaction(banque : Banque):
    """Présente les opérations bancaires jusqu’au choix de retour.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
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


# ======================================================================
# CONSULTATION ET HISTORIQUE
# ======================================================================

def consulter_solde_compte(banque : Banque) -> None :
    """Affiche le titulaire, le type et le solde actuel d’un compte existant.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    try :
        numero = recuperer_entier_positif("Entrer le numero du compte : ")
        compte = banque.rechercher_compte(numero)

        if compte is None :
            raise ValueError("Compte introuvable ")
        
        solde = compte.consulter_solde()

    except ValueError as error :
        print(error)
    else :
        afficher_menu_principale("CONSULTATION DU SOLDE")
        print()
        print()
        print("Numéro du compte : ", compte.numero)
        print()
        print()
        print("Titulaire : ", compte.titulaire)
        print(F"Type : {type(compte).__name__}")
        print(F"Solde actuel : {solde:.2f} $" )
        print()
        print("========================================")

def consulter_historique_compte(banque : Banque) -> None : 
    """Affiche les opérations enregistrées et le solde actuel d’un compte.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    try :
            numero = recuperer_entier_positif("Entrer le numero du compte : ")
            compte = banque.rechercher_compte(numero)
    
            if compte is None :
                raise ValueError("Compte introuvable ")
            solde = compte.consulter_solde()
    
    except ValueError as error : 
        print(error)
    
    else :
        afficher_menu_principale("HISTORIQUE BANCAIRE")
        print("Numero du compte : ", compte.numero)
        print("Titulaire : ", compte.titulaire)
        print(F"Type : {type(compte).__name__}")
        print()
        print()
        print("========== TRANSACTIONS ==========")
        # Vérifier la liste, et non la valeur de retour de la méthode d’affichage.
        if len(compte.historique) == 0 :
            print("Aucun historique pour le moment")
        else :
            compte.afficher_historique()
        print("------------------------------------------")
        print(F"Solde actuel : {solde:.2f} $")

def consulter_historique_client(banque: Banque) -> None:
    """Affiche les historiques séparément pour chaque compte du client ainsi que son solde total.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    try:
        identifiant = recuperer_entier_positif(
            "Entrer l'identifiant du client : "
        )
        client = banque.rechercher_client(identifiant)

        if client is None:
            raise ValueError("Client introuvable")

    except ValueError as error:
        print(error)

    else:
        afficher_menu_principale("HISTORIQUE GLOBAL DU CLIENT")

        print("Identifiant : ", client.identifiant)
        print("Nom : ", client.nom)
        print("Prénom : ", client.prenom)
        print("Nombre de comptes : ", len(client.compte))

        # Un client sans compte est un cas normal.
        if len(client.compte) == 0:
            print("Vous n'avez pas encore de compte")

        else:
            # Parcourir les comptes pour présenter leurs historiques séparément.
            for compte in client.compte:
                print(f"========== COMPTE {compte.numero} ==========")
                print(f"Type : {type(compte).__name__}")
                print()

                if len(compte.historique) != 0:
                    compte.afficher_historique()
                else:
                    print("Aucune transaction enregistrée")

                solde = compte.consulter_solde()
                print(f"Solde actuel : {solde:.2f} $")
                print()

        # Afficher le total une seule fois, après le parcours des comptes.
        print("========================================")
        solde_total = client.solde_total()
        print(f"Solde total du client : {solde_total:.2f} $")
        print("========================================")

def consulter_solde_total_client(banque: Banque) -> None:
    """Affiche les informations du client, son nombre de comptes et la somme de leurs soldes.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    try:
        identifiant = recuperer_entier_positif(
            "Entrer l'identifiant du client : "
        )
        client = banque.rechercher_client(identifiant)

        if client is None:
            raise ValueError("Client introuvable")

        solde = client.solde_total()

    except ValueError as error:
        print(error)

    else:
        afficher_menu_principale("CONSULTATION DU SOLDE TOTAL")

        print("Identifiant : ", client.identifiant)
        print("Nom : ", client.nom)
        print("Prénom : ", client.prenom)
        print()
        print("Nombre de comptes : ", len(client.compte))
        print()
        print("========================================")
        print(f"Solde total : {solde:.2f} $")
        print("========================================")

    
def menu_consultation(banque: Banque) -> None:
    """Présente les opérations de consultation en lecture seule jusqu’au choix de retour.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    while True:
        afficher_menu_principale("CONSULTATION ET HISTORIQUE")

        print("""
        1. Consulter le solde d'un compte
        2. Consulter l'historique d'un compte
        3. Consulter le solde total d'un client
        4. Consulter l'historique global d'un client
        0. Retour au menu principal
        ========================================
        """)

        choix = recuperer_choix(0, 4)

        match choix:
            case 1:
                consulter_solde_compte(banque)

            case 2:
                consulter_historique_compte(banque)

            case 3:
                consulter_solde_total_client(banque)

            case 4:
                consulter_historique_client(banque)

            case 0:
                print("Retour au menu principal")
                break


# ======================================================================
# STATISTIQUES DE LA BANQUE
# ======================================================================

def afficher_statistiques_generales(banque: Banque) -> None:
    """Présente les effectifs, la répartition des comptes et les agrégats financiers calculés par la banque.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    afficher_menu_principale("STATISTIQUES GÉNÉRALES")
    print()
    print()
    print(F"Banque : {banque.nom}")
    print()
    print()
    # Les statistiques sont calculées par les méthodes de Banque.
    print(F"Nombre de clients             : {len(banque.clients)}")
    nombre = banque.nombre_comptes_total()
    print(F"Nombre total de compte        : {nombre}")
    print()
    print()
    print("========== RÉPARTITION ==========")
    print()
    print()
    compte_courant = banque.nombre_comptes_courants()
    compte_epargne = banque.nombre_comptes_epargne()
    print(F"Comptes courants           : {compte_courant}")
    print(F"COmptes épargne            : {compte_epargne}")
    print()
    print()
    print()
    print("========== DONNÉES FINANCIÈRES ==========")
    print()
    print()
    capital_total = banque.capital_total()
    print(F"Capital total                 : {capital_total:.2f} $")
    solde_compte = banque.solde_moyen_par_compte()
    print(F"Solde moyen par compte        : {solde_compte:.2f} $")
    solde_client = banque.solde_moyen_par_client()
    print(f"Solde moyen par client         : {solde_client:.2f} $")
    print()
    print()
    print("========================================")

def afficher_capital_total(banque: Banque) -> None:
    """Affiche le nombre de clients et de comptes ainsi que la somme des soldes.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    afficher_menu_principale("CAPITAL TOTAL DE LA BANQUE")
    print()
    print()
    print("Banque : ", banque.nom)
    print()
    print()
    count = banque.nombre_comptes_total()
    print("Nombre de clients : ", len(banque.clients))
    print("Nombre de comptes : ", count)
    print()
    print()
    montant = banque.capital_total()
    print(F"Capital total : {montant:.2f} $")
    print()
    print()
    print("========================================")

def afficher_client_le_plus_riche(banque: Banque) -> None:
    """Affiche le client dont le solde total est maximal, ou signale une banque vide.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    afficher_menu_principale("CLIENT LE PLUS RICHE")
    print()
    print()
    print("Banque : ", banque.nom)
    client = banque.client_le_plus_riche()

    # La recherche peut renvoyer None lorsque la banque est vide.
    if client is not None:
        print("Identifiant : ", client.identifiant)
        print("Nom : ", client.nom )
        print("Prénom : ", client.prenom)
        print("Nombre de comptes : ", len(client.compte))
        print()
        print()
        solde_total = client.solde_total()
        print(f"Fortune totale : {solde_total:.2f} $")
        print()
        print()
        print("========================================")

    else :
        print("Aucun client ")

def afficher_comptes_a_decouvert(banque: Banque) -> None:
    """Affiche les comptes à solde négatif sélectionnés par la banque, sans modifier leurs soldes.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    afficher_menu_principale("COMPTES À DÉCOUVERT")
    print()
    print()
    print("Banque : ", banque.nom)
    print()
    print()
    # Récupérer les objets déjà filtrés par la logique métier.
    nombre_compte = banque.comptes_a_decouvert()
    print("Nombre de compte a découvert : ", len(nombre_compte))
    print()
    print()
    if len(nombre_compte) != 0:
        for compte in nombre_compte :
          print("========== COMPTE ",compte.numero, "========== ")
          print()
          print()
          print("Titulaire : ", compte.titulaire )
          print("Type : ", type(compte).__name__)
          solde = compte.consulter_solde()
          print(f"Solde actuel : {solde:.2f} $ ")
          

    else :
        print("Aucun compte a decouvert ")
    print("========================================")


def afficher_repartition_comptes(banque: Banque) -> None:
    """Affiche les effectifs et pourcentages par type de compte, ou signale l’absence de comptes.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    afficher_menu_principale("RÉPARTITION DES COMPTES")
    print()
    print()
    print("Banque : ", banque.nom )
    print()
    print()
    count = banque.nombre_comptes_total()
    # Ne présenter la répartition que si des comptes existent.
    if count != 0 :

        print("Nombre total de comptes : ", count )
        print()
        print()
        nbre_courant = banque.nombre_comptes_courants()
        percent_courant = banque.pourcentage_comptes_courants()
        # Les pourcentages sont déjà exprimés sur 100 ; ne pas utiliser le format :.2%.
        print(f"Comptes courants :  {nbre_courant} ({percent_courant:.2f}%)")

        nbre_epargne = banque.nombre_comptes_epargne()
        percent_epargne = banque.pourcentage_comptes_epargne()
        print(f"comptes epargnes : {nbre_epargne} ({percent_epargne:.2f}%)")
        print()
        print()
        print("========================================")
    else :
        print("Banque pas encore de compte")

def menu_statistique(banque : Banque) -> None :
    """Présente les cinq rapports statistiques jusqu’au choix de retour.

    Args:
        banque: Instance de Banque utilisée pendant la session.
    """
    while True : 
        afficher_menu_principale("STATISTIQUES DE LA BANQUE")
        print("""
                1. Afficher les statistiques générales 
                2. Afficher le capital total 
                3. Afficher le client le plus riche 
                4. Afficher la répartition des comptes
                5. Afficher les comptes a découvert 
                0. Retour au menu principal 
                  """)
            
        # Reutiliser la meme instance de banque pour chaque rapport.
        choix = recuperer_choix(0, 5) 
        match choix :
            case 1 :
                afficher_statistiques_generales(banque)
            case 2 :
                afficher_capital_total(banque)
            case 3 :
                afficher_client_le_plus_riche(banque)
            case 4 :
                afficher_repartition_comptes(banque)
            case 5 :
                afficher_comptes_a_decouvert(banque)
            case 0 :
                print("Retour au menu principal")
                break
