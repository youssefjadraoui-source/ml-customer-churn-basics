# 1. Image officielle Python 3.10
FROM python:3.10-slim

# 2. Répertoire de travail
WORKDIR /workspace

# 3. Installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copie du dossier source (contient déjà tes scripts)
COPY src/ ./src/

# 5. Point d'entrée (Ajuste "main.py" si ton script porte un autre nom)
CMD ["python", "src/main.py"]