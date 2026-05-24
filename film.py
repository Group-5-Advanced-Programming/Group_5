class Film:
    def __init__(self, titre, genre, duree, prix):
        self.titre = titre        # str
        self.genre = genre        # str
        self.duree = duree        # int (en minutes)
        self.prix = prix          # float (en FCFA)

    def __str__(self):
        return (f"🎬 Film    : {self.titre}\n"
                f"   Genre   : {self.genre}\n"
                f"   Durée   : {self.duree} minutes\n"
                f"   Prix    : {self.prix} FCFA")

    @staticmethod
    def est_long(duree):
        """Un film est considéré long s'il dépasse 120 minutes."""
        return duree > 120