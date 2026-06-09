import pandas as pd
import psycopg2

# Connexion PostgreSQL
conn = psycopg2.connect(
    dbname="neovolt",
    user="admin",
    password="admin",
    host="localhost",
    port="5432"
)

print("Connexion OK ✔")

# Charger la table finale
df = pd.read_sql("SELECT * FROM dataset_final", conn)

print("Données chargées ✔")
print("Shape :", df.shape)

# Export CSV
df.to_csv("dataset_final.csv", index=False)

print("CSV exporté ✔")

# Fermeture
conn.close()
print("Connexion fermée ✔")