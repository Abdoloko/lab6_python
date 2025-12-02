# Gestion de tâches avec Mixins en Python

## Objectif pédagogique
- Illustrer l'intérêt des Mixins pour composer des comportements transversaux.
- Séparer les responsabilités : validation, historique, journalisation.
- Favoriser la réutilisation et la modularité du code.

## Fonctionnalités
- Validation automatique du titre
- Historique des modifications
- Journalisation des actions dans la console
- Méthode `mettre_a_jour()` pour modifier la description
- Méthode `afficher_historique()` pour consulter les anciennes versions

## Structure du projet
gestion_taches/
├─ tache.py           # Classe Tâche + mixins
├─ main.py            # Exemple d'utilisation
├─ test_tache.py      # Tests unitaires pytest
└─ README.md          # Documentation

## Exécution
```bash
python main.py
pytest test_tache.py
