# -*- coding: utf-8 -*-

"""
Système de réservation de billets de cinéma - Cinéma Burkina
Ceci est un fichier autonome sans imports externes.
"""

class Film:
    """Classe parente représentant un film."""
    def __init__(self, titre, genre, duree, prix):
        self.titre = titre
        self.genre = genre
        self.duree = duree  # en minutes
        self.prix = prix    # en FCFA

    def __str__(self):
        return f"{self.titre} ({self.genre}) - {self.duree} min - {self.prix} FCFA"

    @staticmethod
    def is_long_film(duree):
        """Retourne True si le film dure plus de 120 minutes."""
        return duree > 120


class FilmEnSalle(Film):
    """Classe enfant représentant un film projeté dans une salle spécifique."""
    def __init__(self, titre, genre, duree, prix, numero_salle, places_disponibles):
        # Appel du constructeur de la classe parente
        super().__init__(titre, genre, duree, prix)
        self.numero_salle = numero_salle
        self.places_disponibles = places_disponibles

    def reserver(self, nb_billets):
        """Réduit le nombre de places disponibles après une réservation."""
        if nb_billets <= self.places_disponibles:
            self.places_disponibles -= nb_billets
            return True
        return False


def saisir_entier_positif(message):
    """Demande un entier positif à l'utilisateur avec validation."""
    while True:
        try:
            valeur = int(input(message))
            if valeur > 0:
                return valeur
            else:
                print("Erreur : Veuillez entrer un nombre entier strictement positif.")
        except ValueError:
            print("Erreur : Saisie invalide. Un nombre entier est attendu.")


def saisir_float_positif(message):
    """Demande un nombre décimal positif à l'utilisateur avec validation."""
    while True:
        try:
            valeur = float(input(message))
            if valeur > 0:
                return valeur
            else:
                print("Erreur : Veuillez entrer un nombre positif.")
        except ValueError:
            print("Erreur : Saisie invalide. Un nombre est attendu.")


def main():
    print("="*40)
    print("BIENVENUE AU CINÉMA BURKINA")
    print("="*40)

    # 1. Titre du film
    titre = input("Entrez le titre du film : ").strip()
    while not titre:
        print("Le titre ne peut pas être vide.")
        titre = input("Entrez le titre du film : ").strip()

    # 2. Genre du film
    genre = input("Entrez le genre du film : ").strip()
    while not genre:
        print("Le genre ne peut pas être vide.")
        genre = input("Entrez le genre du film : ").strip()

    # 3. Durée du film (int positif)
    duree = saisir_entier_positif("Entrez la durée du film (en minutes) : ")

    # 4. Prix du billet (float positif)
    prix = saisir_float_positif("Entrez le prix du billet (en FCFA) : ")

    # 5. Numéro de salle (int positif)
    num_salle = saisir_entier_positif("Entrez le numéro de la salle : ")

    # 6. Nombre de places disponibles (int positif)
    places_total = saisir_entier_positif("Entrez le nombre de places disponibles en salle : ")

    # Création de l'objet FilmEnSalle
    film_en_salle = FilmEnSalle(titre, genre, duree, prix, num_salle, places_total)

    print("\n--- Informations Client ---")
    
    # 7. Nom du client
    nom_client = input("Entrez votre nom : ").strip()
    while not nom_client:
        print("Le nom ne peut pas être vide.")
        nom_client = input("Entrez votre nom : ").strip()

    # 8. Âge du client (int positif)
    age_client = saisir_entier_positif("Entrez votre âge : ")

    # 9. Le client est-il membre ? (oui/non -> bool)
    while True:
        reponse_membre = input("Êtes-vous membre du Cinéma Burkina ? (oui/non) : ").lower().strip()
        if reponse_membre in ["oui", "non"]:
            is_member = (reponse_membre == "oui")
            break
        else:
            print("Veuillez répondre par 'oui' ou 'non'.")

    # 10. Nombre de billets souhaités (int positif et validation stock)
    while True:
        nb_billets = saisir_entier_positif("Combien de billets souhaitez-vous acheter ? : ")
        if nb_billets <= film_en_salle.places_disponibles:
            break
        else:
            print(f"Erreur : Il ne reste que {film_en_salle.places_disponibles} places.")

    # Application de la réservation
    film_en_salle.reserver(nb_billets)

    # Calculs
    total_brut = nb_billets * film_en_salle.prix
    reduction = 0
    if is_member:
        reduction = total_brut * 0.10
    
    total_final = total_brut - reduction

    # Résumé Final
    print("\n" + "="*50)
    print(f" RÉCAPITULATIF DE RÉSERVATION - {nom_client.upper()}")
    print("="*50)
    print(f"Cinéma          : Cinéma Burkina")
    print(f"Film            : {film_en_salle.titre}")
    print(f"Genre           : {film_en_salle.genre}")
    print(f"Durée           : {film_en_salle.duree} min")
    
    # Mention si le film est long via @staticmethod
    type_film = "Film Long (Durée > 2h)" if Film.is_long_film(film_en_salle.duree) else "Film Standard"
    print(f"Type de film    : {type_film}")
    
    print(f"Salle n°        : {film_en_salle.numero_salle}")
    print(f"Nombre billets  : {nb_billets}")
    print("-" * 30)
    print(f"Total brut      : {total_brut:,.2f} FCFA")
    
    if is_member:
        print(f"Réduction (10%) : -{reduction:,.2f} FCFA")
    else:
        print("Réduction       : Aucune (Non membre)")
    
    print(f"TOTAL À PAYER   : {total_final:,.2f} FCFA")
    print("-" * 30)
    print(f"Places restantes en salle : {film_en_salle.places_disponibles}")
    print("="*50)
    print("Merci de votre visite et bon film !")

if __name__ == "__main__":
    main()
