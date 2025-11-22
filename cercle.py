from math import pi

class Cercle:
    def __init__(self, rayon: float):

        self.rayon = rayon

    @property
    def rayon(self):
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float):
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        self._rayon = valeur

    @property
    def perimetre(self):
        """2πr"""
        return 2 * pi * self._rayon

    @property
    def surface(self):
        """πr²"""
        return pi * (self._rayon ** 2)

  
    def agrandir(self, pourcentage: float):
        """Augmente le rayon de `pourcentage` %. Exemple : 10 augmente le rayon de 10%."""
        facteur = 1 + pourcentage / 100
        nouveau_rayon = self._rayon * facteur
        self.rayon = nouveau_rayon  
