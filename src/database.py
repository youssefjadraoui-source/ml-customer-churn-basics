import pandas as pd

# 1. Importation de la fonction pour créer le moteur
from sqlalchemy import create_engine 
from dotenv import load_dotenv
load_dotenv()

def get_engine():
    """Crée et retourne un moteur SQLAlchemy pour PostgreSQL."""
    # 1. Récupération des variables d'environnement
    import os
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    dbname = os.getenv("DB_NAME")
    
    # 2. Création de l'URL de connexion
    url = f"postgresql://{user}:{password}@{host}:{port}/{dbname}"
    
    # 3. Création du moteur SQLAlchemy
    engine = create_engine(url)
    
    return engine

def load_to_postgres(df: pd.DataFrame, table_name: str):
    """Envoie le DataFrame Pandas dans la base de données PostgreSQL."""
    engine = get_engine()
    
    # 2. On utilise la méthode Pandas pour envoyer vers SQL
    # L'argument if_exists="replace" écrase la table si elle existe déjà (utile pour nos tests)
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)
    print(f"✅ Données chargées avec succès dans la table '{table_name}'.")

def query_satisfaction_evolution() -> pd.DataFrame:
    """Récupère les données avec la satisfaction précédente via SQL."""
    engine = get_engine()
    
    # 3. La requête SQL avec la fonction analytique LAG
    # Note : On suppose que notre table a une colonne 'id' pour définir l'ordre chronologique
    requete_sql = """
        SELECT 
            id,
            statut,
            satisfaction,
            lag(satisfaction, 1) OVER (ORDER BY id) AS satisfaction_precedente
        FROM churn_table
    """
    
    # 4. On utilise Pandas pour lire depuis SQL
    df_resultat = pd.read_sql(requete_sql, con=engine)
    return df_resultat
if __name__ == "__main__":
    x = query_satisfaction_evolution()
    print(x)