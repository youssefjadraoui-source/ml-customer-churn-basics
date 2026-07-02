
import pandas as pd

def clean_missing_values(df):
    """Nettoie les valeurs manquantes du DataFrame."""
    df_clean = df.copy()
    
    # 1. Remplacement par la moyenne pour la satisfaction
    if "satisfaction" in df_clean.columns:
        df_clean["satisfaction"] = df_clean["satisfaction"].astype(str).fillna(df_clean["satisfaction"].mean())
        
    # 2. Suppression des lignes sans statut
    if "statut" in df_clean.columns:
        df_clean = df_clean.dropna(subset=["statut"])
        
    return df_clean