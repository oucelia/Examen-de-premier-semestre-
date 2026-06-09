from fastapi import FastAPI
import psycopg2

app = FastAPI()

def get_conn():
    return psycopg2.connect(
        dbname="neovolt",
        user="admin",
        password="admin",
        host="postgres",
        port="5432"
    )

@app.get("/")
def home():
    return {"message": "API Néovolt OK"}

@app.get("/dataset_final")
def get_dataset_final(limit: int = 10):

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM dataset_final
        LIMIT %s
    """, (limit,))

    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]

    cur.close()
    conn.close()

    return [dict(zip(columns, row)) for row in rows]