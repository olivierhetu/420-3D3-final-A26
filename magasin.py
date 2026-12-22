# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================
from Patron_singleton.config import RegistreVentes 
from Patron_composite.employe import Employe
from Patron_composite.composite import Succursale, Region, Compagnie

registre_ventes = RegistreVentes()


def enregistrer_vente(employe_nom: str, montant: float, categorie: str) -> None:
    registre_ventes.enregistrer(employe_nom, montant, categorie)


def total_par_categorie() -> dict:
    return registre_ventes.total_par_categorie()


def historique() -> list:
    return registre_ventes.historique()


# ============================================================
# Employe
# ============================================================



# ============================================================
# Succursale
# ============================================================



# ============================================================
# Compagnie
# ============================================================



# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    enregistrer_vente("Carol", 44.00, "Jeux de société")
    enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {total_par_categorie()}")
