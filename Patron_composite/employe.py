from .feuille import Feuille
from Patron_singleton.config import RegistreVentes

class Employe(Feuille):
    def __init__(self, nom: str):
        super().__init__(nom)

    def to_dict(self):
        return {
        "type": "employe",
        "nom": self._nom,
        "ventes_totales": self.ventes_totales(),
        "nombre_transactions": self.nombre_transactions()
    }

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        total = 0.0
        registre = RegistreVentes()
        for v in registre.historique():
            if v["employe"] == self._nom:
                total += v["montant"]
        return total

    def nombre_transactions(self) -> int:
        count = 0
        registre = RegistreVentes()
        for v in registre.historique():
            if v["employe"] == self._nom:
                count += 1
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")

    