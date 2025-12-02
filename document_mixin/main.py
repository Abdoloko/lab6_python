from document import Document


doc = Document("Rapport", "Contenu initial")
doc.sauvegarder()


doc.modifier_contenu("Contenu révisé")
doc.modifier_contenu("Version finale")

doc.afficher_historique()


print(doc.to_json())
