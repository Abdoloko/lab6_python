import json
from datetime import datetime
import copy

# ---------- Mixins ----------

class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))

class Historisable:
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self, action):
        # Sauvegarde une copie de l'état actuel avec horodatage
        etat = copy.deepcopy(self.__dict__)
        self.historique.append((datetime.now(), action, etat))

    def afficher_historique(self):
        print("=== Historique des modifications ===")
        for dt, action, etat in self.historique:
            print(f"[{dt}] {action} -> {etat}")

class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")

class Contrat(Serializable, Historisable, Journalisable):
    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description
        self.journaliser(f"Contrat {self.id} créé")
        self.enregistrer_etat("Création")

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat("Modification")
        self.description = nouvelle_desc
