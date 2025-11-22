from contact import Contact

class Carnet:
    def __init__(self):
        self._contacts = []   

    def ajouter(self, contact: Contact):
        """Ajoute un contact au carnet."""
        self._contacts.append(contact)

    def recherche(self, fragment: str):
        """Retourne tous les contacts dont le nom contient `fragment` (insensible à la casse)."""
        fragment = fragment.lower()
        return [c for c in self._contacts if fragment in c.nom.lower()]

    def afficher_tous(self):
        """Affiche tous les contacts sur leur propre ligne."""
        for c in self._contacts:
            print(c)

    @property
    def nombre_contacts(self) -> int:
        """Propriété en lecture seule."""
        return len(self._contacts)
