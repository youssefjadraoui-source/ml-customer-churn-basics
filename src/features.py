import pandas as pd

def encode_features(df):
    """Normalise le texte et encode la colonne statut : Resté -> 0, Parti -> 1."""
    df_encoded = df.copy()
    
    if "statut" in df_encoded.columns:
        # Nettoyage des espaces et standardisation de la casse (ex: "RESTÉ " -> "Resté")
        df_encoded["statut"] = df_encoded["statut"].astype(str).str.strip().str.capitalize()
        
        # Encodage numérique
        mapping = {"Resté": 0, "Parti": 1}
        df_encoded["statut"] = df_encoded["statut"].map(mapping)
        
    return df_encoded