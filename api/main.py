from fastapi import FastAPI
import psycopg2

app = FastAPI()

def get_conn():
    return psycopg2.connect(
        dbname="neovolt",
        user="admin",
        password="admin",
        host="postgres",  # IMPORTANT
        port="5432"
    )
# endpoint test
@app.get("/")
def home():
    return {"message": "API Néovolt OK"}

# endpoint données consommation
@app.get("/consommation")
def get_data(limit: int = 10):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(f"""
        SELECT id_pdl, consommation_kwh, zone
        FROM releves_consommation
        LIMIT {limit}
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [
        {
            "id_pdl": r[0],
            "consommation_kwh": r[1],
            "zone": r[2]
        }
        for r in rows
    ]