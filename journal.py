from datetime import datetime

class JournalTaches:
    def __enter__(self):
       
        self._f = open("journal.txt", "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str):
        """Écrit une ligne : date-heure ISO + tâche."""
        horodatage = datetime.now().isoformat()
        self._f.write(f"{horodatage} — {tache}\n")

    def __exit__(self, exc_type, exc, tb):
       
        if self._f:
            self._f.close()
     
        return False

   
    @classmethod
    def lire(cls):
        """Affiche le journal du plus récent au plus ancien."""
        try:
            with open("journal.txt", "r", encoding="utf-8") as f:
                lignes = f.readlines()
        except FileNotFoundError:
            print("Aucun journal trouvé.")
            return

        for ligne in reversed(lignes):
            print(ligne.rstrip())
