from datetime import datetime
import json
import copy

# ---------- Mixins ----------

class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")

class Validable:
    def valider(self):
        if not getattr(self, "titre", None) or not self.titre.strip():
            raise ValueError("Titre manquant")
        print("Validation OK")

class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)

class Historisable:
    def __init__(self):
        self._historique = []

    def enregistrer_historique(self, action):
        etat = copy.deepcopy(self.__dict__)
        self._historique.append((datetime.now(), action, etat))

    def afficher_historique(self):
        print("=== Historique ===")
        for dt, action, etat in self._historique:
            print(f"[{dt}] {action} -> {etat}")

# ---------- Classe principale ----------

class Document(Horodatable, Validable, Serializable, Historisable):
    def __init__(self, titre, contenu):
        Historisable.__init__(self)
        self.titre = titre
        self.contenu = contenu

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.enregistrer_historique("sauvegarde")
        print(f"Document '{self.titre}' sauvegardé.")

    def modifier_contenu(self, nouveau_contenu):
        self.enregistrer_historique("modification")
        self.contenu = nouveau_contenu
        self.sauvegarder()
