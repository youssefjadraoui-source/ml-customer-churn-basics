import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score
import joblib
# Importation de nos propres modules locaux
from src.data import load_data, clean_missing_values
from src.features import encode_features
from src.models import train_logistic_regression

def run_pipeline():
    # 1. Simulation de l'arrivée de données brutes
    # Dans un vrai projet, on utiliserait : df_brut = load_data("data/raw/clients.csv")
    donnees_serveur = {
        "satisfaction": [4.5, np.nan, 1.2, 3.8, 4.0, 1.5,4.0, 2.0, 1.2,],
        "statut": ["Resté", "Parti", "Parti", "Resté", np.nan, "Parti","Resté", "Parti", "Parti"]
    }

    df_brut = pd.DataFrame(donnees_serveur)
    
    print("🚀 Démarrage du Pipeline Modulaire...")

    # 2. Nettoyage (via src/data.py)
    df_nettoye = clean_missing_values(df_brut)
    
    # 3. Encodage des features (via src/features.py)
    df_transforme = encode_features(df_nettoye)
    
    # 4. Séparation Matrix X / Vector y
    X = df_transforme[["satisfaction"]]
    y = df_transforme["statut"]
    
    # 5. Découpage Train / Test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
 

# Chargement
    model = train_logistic_regression(X_train, y_train)
    
    
    # 7. Évaluation finale
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()
    
    print("\n📊 --- RÉSULTATS DU PIPELINE MODULAIRE ---")
    print(f"🎯 Accuracy : {accuracy * 100}%")
    print(f"✅ Vrais Négatifs (TN) : {tn}")
    print(f"⚠️ Faux Positifs (FP) : {fp}")
    print(f"⚠️ Faux Négatifs (FN) : {fn}")
    print(f"🎯 Vrais Positifs (TP) : {tp}")

if __name__ == "__main__":
    run_pipeline()