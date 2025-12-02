import pytest
from document import Document

def test_sauvegarde_valide():
    doc = Document("Doc1", "Contenu")
    doc.sauvegarder()
    assert doc.titre == "Doc1"
    assert doc.contenu == "Contenu"

def test_titre_vide():
    with pytest.raises(ValueError):
        Document("", "Contenu")

def test_historique():
    doc = Document("Doc2", "Initial")
    doc.modifier_contenu("Maj1")
    doc.modifier_contenu("Maj2")
    assert len(doc._historique) == 3  

def test_serializable():
    doc = Document("Doc3", "Contenu")
    json_str = doc.to_json()
    assert "Doc3" in json_str
