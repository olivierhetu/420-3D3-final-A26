from .composant import ComposantVentes
from abc import ABC, abstractmethod


class CompositeVentes(ComposantVentes):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._composants = []

    def ajouter(self, composant: ComposantVentes):
        self._composants.append(composant)

    def retirer(self, composant: ComposantVentes):
        self._composants.remove(composant)

    def ventes_totales(self) -> float:
        return sum(composant.ventes_totales() for composant in self._composants)

    def nombre_transactions(self) -> int:
        return sum(composant.nombre_transactions() for composant in self._composants)

    def afficher(self) -> dict:
        return {
            "nom": self.nom,
            "ventes_totales": self.ventes_totales(),
            "nombre_transactions": self.nombre_transactions()
        }

    def to_dict(self) -> dict:
        return {
            "nom": self.nom,
            "composants": [composant.to_dict() for composant in self._composants]
        }

class Magasin(CompositeVentes):
    pass

class Succursale(CompositeVentes):
    pass

class Region(CompositeVentes):
    pass

class Compagnie(CompositeVentes):
    pass
