from datetime import datetime
import copy

# ---------- Mixins ----------

class ValidationMixin:
    def valider(self):
        if not getattr(self, "titre", None) or not self.titre.strip():
            raise ValueError("Le titre de la tâche est obligatoire.")
        print("Validation OK")

class HistoriqueMixin:
    def __init__(self):
        self._historique = []

    def enregistrer_historique(self):
        etat = copy.deepcopy(self.__dict__)
        self._historique.append((datetime.now(), etat))

    def afficher_historique(self):
        print("=== Historique des modifications ===")
        for dt, etat in self._historique:
            desc = etat.get("description", "")
            print(f"[{dt}] {desc}")

class JournalisationMixin:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")

# ---------- Classe principale ----------

class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        HistoriqueMixin.__init__(self)
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.journaliser(f"Tâche '{self.titre}' créée")
        self.valider()
        self.enregistrer_historique()

    def mettre_a_jour(self, nouvelle_description):
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'")
        self.enregistrer_historique()
        self.description = nouvelle_description
        self.valider()
