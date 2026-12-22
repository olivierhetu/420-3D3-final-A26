
from abc import ABC, abstractmethod


class ComposantVentes(ABC):

    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self) -> dict:
        pass

    @abstractmethod
    def to_dict(self) -> dict:
        pass
