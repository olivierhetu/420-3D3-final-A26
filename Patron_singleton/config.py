class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []

        return cls._instance

    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({
            "employe": employe_nom,
            "montant": montant,
            "categorie": categorie
        })

    def total_par_categorie(self) -> dict:
        totaux = {}

        for vente in self._ventes:
            categorie = vente["categorie"]
            totaux[categorie] = totaux.get(categorie, 0.0) + vente["montant"]

        return totaux

    def historique(self) -> list:
        return list(self._ventes)
