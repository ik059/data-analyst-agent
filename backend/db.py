import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

def run_query(sql):
    with psycopg.connect(
        host=os.environ.get("DB_HOST", "127.0.0.1"),
        port=os.environ.get("DB_PORT", "5433"),
        dbname="shop",
        user="ai_reader",
        password=os.environ["AI_DB_PASSWORD"]
    ) as conn:
        curr = conn.execute(sql)
        columns = [col.name for col in curr.description]
        return columns, curr.fetchall()

if __name__ == "__main__":
    print(run_query("SELECT COUNT(*) AS orders FROM orders;"))