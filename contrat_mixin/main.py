from contrat import Contrat

# Création d'un contrat
c = Contrat(1, "Description initiale")

# Modification du contrat
c.modifier("Description révisée")
c.modifier("Version finale")

# Sérialisation JSON
print(c.to_json())

# Affichage de l'historique
c.afficher_historique()
