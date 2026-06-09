import pandas as pd
import psycopg2
from sqlalchemy import create_engine
import os

# =========================
# 1. CONNEXION POSTGRESQL
# =========================
engine = create_engine(
    "postgresql+psycopg2://admin:admin@localhost:5432/neovolt"
)

conn = psycopg2.connect(
    dbname="neovolt",
    user="admin",
    password="admin",
    host="localhost",
    port="5432"
)

print("Connexion OK ✔")

# =========================
# 2. CHARGEMENT DES TABLES
# =========================
consommation = pd.read_sql("SELECT * FROM releves_consommation", conn)
meteo = pd.read_sql("SELECT * FROM raw_meteo", conn)
compteur = pd.read_sql("SELECT * FROM raw_compteurs", conn)
client = pd.read_sql("SELECT * FROM raw_clients", conn)

print("Tables chargées ✔")

# =========================
# 3. NORMALISATION
# =========================
consommation["date"] = pd.to_datetime(consommation["date"]).dt.date
meteo["date"] = pd.to_datetime(meteo["date"]).dt.date

consommation["zone"] = consommation["zone"].str.lower()
meteo["zone"] = meteo["zone"].str.lower()

# =========================
# 4. SUPPRESSION id
# =========================
consommation = consommation.drop(columns=["id"], errors="ignore")
meteo = meteo.drop(columns=["id"], errors="ignore")
compteur = compteur.drop(columns=["id"], errors="ignore")
client = client.drop(columns=["id"], errors="ignore")

# =========================
# 5. FUSION
# =========================
data = consommation.merge(meteo, on=["date", "zone"], how="left")
data = data.merge(compteur, on=["id_pdl", "zone"], how="left")
data = data.merge(client, on="id_client", how="left")

print("Fusion OK ✔")
print("Shape:", data.shape)

# =========================
# 6. FEATURE ENGINEERING
# =========================
data["mois"] = pd.to_datetime(data["date"]).dt.month
data["jour_semaine"] = pd.to_datetime(data["date"]).dt.dayofweek
data["amplitude_temp"] = data["temp_max_c"] - data["temp_min_c"]

# =========================
# 7. NETTOYAGE SAFE
# =========================
data = data.dropna(subset=["consommation_kwh", "date"])

for col in ["temp_min_c", "temp_max_c", "temp_moyenne_c"]:
    if col in data.columns:
        data[col] = data[col].fillna(data[col].median())

# =========================
# 8. ENCODAGE
# =========================
data = pd.get_dummies(
    data,
    columns=[
        "zone",
        "type_client",
        "type_chauffage",
        "type_compteur",
        "statut",
        "segment",
        "commune",
        "mois",
        "jour_semaine"
    ],
    drop_first=True
)

# =========================
# 9. SUPPRESSION COLONNES
# =========================
data = data.drop(columns=[
    "date",
    "date_pose",
    "date_entree",
    "id_pdl",
    "id_client",
    "code_postal"
], errors="ignore")

# =========================
# 10. VARIABLES ML
# =========================
X = data.drop(columns=["consommation_kwh"])
y = data["consommation_kwh"]

print("Dataset prêt ✔")
print("Shape X:", X.shape)
print("Shape y:", y.shape)

# =========================
# 11. EXPORT CSV
# =========================
os.makedirs("../data", exist_ok=True)

data.to_csv("../data/dataset_final.csv", index=False)
print("CSV exporté ✔")

# =========================
# 12. EXPORT POSTGRESQL (AVEC DEBUG AJOUTÉ)
# =========================
try:
    print("AVANT EXPORT SQL")
    
    data.to_sql(
        "dataset_final",
        engine,
        if_exists="replace",
        index=False
    )
    
    print("APRÈS EXPORT SQL ✔")
    print("dataset_final créé en base ✔")

except Exception as e:
    print("Erreur SQL:", e)

# =========================
# 13. FERMETURE
# =========================
conn.close()
print("Connexion fermée ✔")