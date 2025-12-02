import pytest
from contrat import Contrat

def test_creation():
    c = Contrat(1, "Desc initiale")
    assert c.id == 1
    assert c.description == "Desc initiale"
    assert len(c.historique) == 1  # création

def test_modification_historique():
    c = Contrat(2, "Desc1")
    c.modifier("Desc2")
    c.modifier("Desc3")
    assert len(c.historique) == 3  # création + 2 modifications

def test_serialization():
    c = Contrat(3, "Contenu")
    json_str = c.to_json()
    assert "3" in json_str
    assert "Contenu" in json_str

def test_affichage_historique(capsys):
    c = Contrat(4, "Init")
    c.modifier("Maj")
    c.afficher_historique()
    captured = capsys.readouterr()
    assert "Historique" in captured.out
