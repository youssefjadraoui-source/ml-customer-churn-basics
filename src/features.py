import pandas as pd

def encode_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Transforme les variables textuelles/catégorielles en valeurs numériques
    exploitables par le modèle de Machine Learning.
    
    Args:
        df (pd.DataFrame): Le DataFrame nettoyé.
        
    Returns:
        pd.DataFrame: Le DataFrame transformé avec la variable cible encodée.
    """
    # Règle d'or : On sécurise la mémoire avec une copie
    df_copy = df.copy()
    
    # Définition du dictionnaire de mapping pour le Churn
    mapping_statut = {"Resté": 0, "Parti": 1}
    
    # Application de la transformation
    df_copy["statut"] = df_copy["statut"].map(mapping_statut)
    
    return df_copy