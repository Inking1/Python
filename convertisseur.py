class Convertisseur:

    taux_eur_dh = 10.9

    @staticmethod
    def vers_dh(euros: float) -> float:
        """Convertit des euros vers dirhams."""
        return euros * Convertisseur.taux_eur_dh

    @staticmethod
    def vers_eur(dirhams: float) -> float:
        """Convertit des dirhams vers euros en utilisant le taux actuel."""
        return dirhams / Convertisseur.taux_eur_dh

    @classmethod
    def mettre_a_jour_taux(cls, nv_taux: float):
        """Met à jour le taux de conversion pour toute la classe."""
        cls.taux_eur_dh = nv_taux
