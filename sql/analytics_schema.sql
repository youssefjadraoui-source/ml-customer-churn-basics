CREATE TABLE clients (
    client_id SERIAL PRIMARY KEY,
    date_inscription DATE DEFAULT CURRENT_DATE,
    pays VARCHAR(50)
);

-- Création de l'index B-Tree sur le pays
CREATE INDEX idx_clients_pays ON clients(pays);

CREATE TABLE interactions (
    interaction_id SERIAL PRIMARY KEY,
    -- CORRECTION 1 : Le type doit être INT (comme le client_id de la table clients)
    client_id INT, 
    score_satisfaction FLOAT,
    type_contrat VARCHAR(30),
    
    -- CORRECTION 2 : Syntaxe standard pour la clé étrangère
    CONSTRAINT fk_clients FOREIGN KEY (client_id) REFERENCES clients(client_id)
);
SELECT 
    c.pays,
    i.type_contrat,
    ROUND(AVG(i.score_satisfaction), 2) AS avg_score_satisfaction
FROM interactions i 
INNER JOIN clients c ON c.client_id = i.client_id 
GROUP BY c.pays, i.type_contrat                                                       
HAVING AVG(i.score_satisfaction) > 2.0;