from db import run_query
from llm import generate_sql

def clean_sql(text):
    text = text.strip()
    text = text.removeprefix("```sql").removeprefix("```")
    text = text.removesuffix("```")
    return text.strip()

def ask(question):
    sql = generate_sql(question)
    columns, rows = run_query(sql)
    return sql, columns, rows

if __name__ == "__main__":
    sql,columns,rows = ask("How many orders are in shipment and not delivered?")
    print(sql)
    print(columns)
    print(rows)