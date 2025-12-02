# Gestion de contrats avec Mixins en Python

## Objectif pédagogique
- Approfondir l’usage des Mixins pour structurer des comportements transversaux.
- Implémenter journalisation, historique et sérialisation JSON.
- Favoriser la réutilisation et la modularité du code.

## Fonctionnalités
- Journalisation automatique des actions
- Historique des modifications
- Sérialisation JSON (`to_json()` et `from_json()`)
- Méthode `modifier()` pour mettre à jour le contrat
- Affichage de l’historique des états

## Structure du projet
contrat_mixin/
├─ contrat.py         # Classe Contrat + Mixins
├─ main.py            # Exemple d'utilisation
├─ test_contrat.py    # Tests unitaires pytest
└─ README.md          # Documentation

## Exécution
```bash
python main.py
pytest test_contrat.py
