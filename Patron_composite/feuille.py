from .composant import ComposantVentes
from abc import ABC

class Feuille(ComposantVentes, ABC):
    """Cas de base — un nœud sans enfants."""
    pass