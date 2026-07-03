import pandas as pd
# 1. Importation de la fonction pour créer le moteur
from sqlalchemy import create_engine 

def get_engine():
    """Initialise et retourne la connexion à PostgreSQL."""
    # URL de connexion : dialect+driver://username:password@host:port/database
    db_url = "postgresql://postgres:postgres@localhost:5432/postgres"
    
    # On crée et on retourne le moteur
    return create_engine(db_url)

def load_to_postgres(df: pd.DataFrame, table_name: str):
    """Envoie le DataFrame Pandas dans la base de données PostgreSQL."""
    engine = get_engine()
    
    # 2. On utilise la méthode Pandas pour envoyer vers SQL
    # L'argument if_exists="replace" écrase la table si elle existe déjà (utile pour nos tests)
    df.to_sql(table_name, con=engine, if_exists="append", index=False)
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