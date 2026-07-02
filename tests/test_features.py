import pytest
import pandas as pd
from src.features import encode_features

@pytest.mark.parametrize("statut_brut, valeur_attendue", [
    ("Resté", 0),
    ("Parti", 1),
    ("RESTÉ", 0),  
    ("parti", 1),  
    ("Resté ", 0),
])
def test_encode_features_robustesse(statut_brut, valeur_attendue):
    df_test = pd.DataFrame({"statut": [statut_brut]})
    df_resultat = encode_features(df_test)
    assert df_resultat["statut"].iloc[0] == valeur_attendue