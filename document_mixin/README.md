# Gestion de documents avec Mixins en Python

## Objectif pédagogique
- Découvrir l'utilisation des Mixins pour enrichir des classes principales avec des comportements réutilisables.
- Implémenter des fonctionnalités transversales : horodatage, validation, sérialisation et historique.
- Favoriser la modularité et la réutilisation du code.

## Fonctionnalités
- Validation automatique du titre
- Horodatage des actions
- Historique des sauvegardes et modifications
- Sérialisation JSON
- Méthode `sauvegarder()` et `modifier_contenu()`

## Structure du projet
document_mixin/
├─ document.py        # Classe Document + Mixins
├─ main.py            # Exemple d'utilisation
├─ test_document.py   # Tests unitaires pytest
└─ README.md          # Documentation

## Exécution
```bash
python main.py
pytest test_document.py
