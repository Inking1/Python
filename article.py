class Article:
    def __init__(self, reference: str, designation: str, prix_ht: float, stock: int):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    def valeur_stock(self) -> float:
        """Retourne la valeur du stock (prix HT × quantité en stock)."""
        return self.prix_ht * self.stock

    def __str__(self):
        return (
            f"Réf {self.reference} — {self.designation} : "
            f"{self.stock} unités à {self.prix_ht} € HT"
        )

   
    def approvisionner(self, qte: int):
        """Augmente le stock et écrit dans mouvements.log."""
        self.stock += qte
        with open("mouvements.log", "a", encoding="utf-8") as f:
            f.write(
                f"Approvisionnement {self.reference} (+{qte}) — "
                f"nouveau stock : {self.stock}\n"
            )
