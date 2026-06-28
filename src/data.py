import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    """
    Charge un fichier CSV depuis le disque et le transforme en DataFrame.
    
    Args:
        path (str): Le chemin physique ou relatif du fichier CSV.
        
    Returns:
        pd.DataFrame: Le DataFrame Pandas contenant les données brutes.
    """
    return pd.read_csv(path)


def clean_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoie les valeurs manquantes (NaN) du DataFrame.
    Impute la satisfaction par la moyenne et supprime les lignes sans statut.
    
    Args:
        df (pd.DataFrame): Le DataFrame d'entrée brut.
        
    Returns:
        pd.DataFrame: Un nouveau DataFrame nettoyé et sécurisé.
    """
    # Règle d'or : On fait une copie pour éviter les effets de bord
    df_copy = df.copy()
    
    # 1. Calcul et imputation de la moyenne de satisfaction
    mean_sat = df_copy["satisfaction"].mean()
    df_copy["satisfaction"] = df_copy["satisfaction"].fillna(mean_sat)
    
    # 2. Suppression des lignes vides sur la colonne cible 'statut'
    df_copy = df_copy.dropna(subset=["statut"])
    
    return df_copy