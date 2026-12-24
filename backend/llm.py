from ollama import chat

from schema import get_schema

MODEL = "qwen3:8b"

RULES = """You write PostgreSQL queriws.
Retrun only one SELECT query, with no explanation.
Use only the table and colums in the schema.
Category names are in Portugese. Fro English names, 
join category_translation on product_category_name.

Schema:
"""

def generate_sql(question):
    response = chat(
        model=MODEL,
        messages = [
            {"role":"system","content": RULES + get_schema()},
            {"role":"user", "content":question}
        ],
        think=False,
        options={"temperature":0},
    )
    return response.message.content

if __name__ == "__main__":
    print(generate_sql("How many orders were delivered?"))