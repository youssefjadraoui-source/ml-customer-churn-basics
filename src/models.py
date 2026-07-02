from sklearn.linear_model import LogisticRegression

def train_logistic_regression(X_train, y_train):
    """Entraîne un modèle de régression logistique de base."""
    model = LogisticRegression(random_state=42)
    model.fit(X_train, y_train)
    return model