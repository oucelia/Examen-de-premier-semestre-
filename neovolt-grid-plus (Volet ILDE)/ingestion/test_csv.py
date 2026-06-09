import pandas as pd
import psycopg2

# 1. Charger les données
df = pd.read_csv("data/releves_consommation.csv")

print("CSV chargé ✔")
print("Nombre de lignes :", len(df))

# 2. Connexion PostgreSQL
conn = psycopg2.connect(
    dbname="neovolt",
    user="admin",
    password="admin",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

print("Connexion OK ✔")
print("DEBUT INSERT")

# 3. Ingestion
inserted = 0

for i, row in df.iterrows():

    try:
        if pd.isna(row["consommation_kwh"]):
            continue

        cur.execute("""
            INSERT INTO releves_consommation
            (id_pdl, date, consommation_kwh, zone)
            VALUES (%s, %s, %s, %s)
        """, (
            row["id_pdl"],
            row["date"],
            float(row["consommation_kwh"]),
            row["zone"]
        ))

        inserted += 1

        if inserted % 1000 == 0:
            print(f"{inserted} lignes insérées...")

    except Exception as e:
        print("ERREUR ligne", i, ":", e)
        break

# 4. Commit
conn.commit()

print("FIN INSERT")
print("Total inséré :", inserted)

# 5. Fermeture
cur.close()
conn.close()

print("Ingestion terminée ✔")