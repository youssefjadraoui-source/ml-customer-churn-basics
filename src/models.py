import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib
def train_logistic_regression(X_train: pd.DataFrame, y_train: pd.Series) -> LogisticRegression:
    """
    Instancie et entraîne un modèle de Régression Logistique sur les données d'entraînement.
    
    Args:
        X_train (pd.DataFrame): La matrice des caractéristiques d'entraînement.
        y_train (pd.Series): Le vecteur contenant la variable cible d'entraînement.
        
    Returns:
        LogisticRegression: L'objet modèle Scikit-Learn entraîné et prêt à prédire.
    """
    # 1. Instanciation du modèle
    model = LogisticRegression()
    
    # 2. Phase d'apprentissage
    model.fit(X_train, y_train)
    
    # 3. Retour de l'objet entraîné
    joblib.dump(model, "models/model.pkl")
    return model