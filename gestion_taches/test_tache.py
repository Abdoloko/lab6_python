import pytest
from tache import Tache

def test_creation_valide():
    t = Tache("Titre", "Description initiale")
    assert t.titre == "Titre"
    assert t.description == "Description initiale"

def test_titre_vide():
    with pytest.raises(ValueError):
        Tache("", "Description")

def test_mise_a_jour_historique():
    t = Tache("Tâche 1", "Desc1")
    t.mettre_a_jour("Desc2")
    t.mettre_a_jour("Desc3")
    assert len(t._historique) == 3  # état initial + 2 mises à jour

def test_journalisation(capsys):
    t = Tache("Tâche journal", "Desc")
    t.mettre_a_jour("Nouvelle desc")
    captured = capsys.readouterr()
    assert "Journal" in captured.out
