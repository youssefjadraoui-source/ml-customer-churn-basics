import pandas as pd
import numpy as np
import logging
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score

# Configuration des logs pour la production
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_pipeline():
    logging.info("🚀 DÉMARRAGE DU PIPELINE DE PRODUCTION")
    
    # --- DONNÉES SIMULÉES (Simule l'importation d'un fichier client) ---
    logging.info("📥 Ingestion des données clients...")
    data_brute = {
        "satisfaction": [4.5, np.nan, 1.2, 3.8, 4.0, 1.5, 3.0, 4.2],
        "statut": ["Resté", "Parti", "Parti", "Resté", np.nan, "Parti", "Resté", "Resté"]
    }
    df = pd.DataFrame(data_brute)

    # --- ÉTAPE 1 : NETTOYAGE ---
    logging.info("⚙️ Nettoyage des valeurs manquantes...")
    moyenne_sat = round(df["satisfaction"].mean(), 2)
    df["satisfaction"] = df["satisfaction"].fillna(moyenne_sat)
    df = df.dropna(subset=["statut"])

    # --- ÉTAPE 2 : FEATURE ENGINEERING ---
    logging.info("⚙️ Transformation des variables (Encoding)...")
    mapping = {"Resté": 0, "Parti": 1}
    df["statut"] = df["statut"].map(mapping).astype(int)

    # --- ÉTAPE 3 : SPLIT ---
    X = df[["satisfaction"]]
    y = df["statut"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    # --- ÉTAPE 4 : MODÉLISATION (Random Forest Pro) ---
    logging.info("🧠 Entraînement du modèle Random Forest...")
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    # --- ÉTAPE 5 : ÉVALUATION ---
    logging.info("📊 Évaluation des performances...")
    print("\n" + "="*40)
    print("📊 RAPPORT DE PERFORMANCE DU MODÈLE")
    print("="*40)
    print(classification_report(y_test, y_pred, zero_division=0))
    logging.info("🏁 FIN DU PIPELINE EXÉCUTÉ AVEC SUCCÈS")

if __name__ == "__main__":
    run_pipeline()