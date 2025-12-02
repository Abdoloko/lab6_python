from tache import Tache

# Création d'une tâche
t1 = Tache("Rédiger rapport", "Première version du rapport")

# Mise à jour de la description
t1.mettre_a_jour("Version révisée du rapport")
t1.mettre_a_jour("Version finale du rapport")

# Affichage de l'historique
t1.afficher_historique()
