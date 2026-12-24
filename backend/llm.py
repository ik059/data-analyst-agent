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
ANSWER_RULES = """Answer the question in one full, short sentence.
Include the names and the numbers from the result.
Use only values from the result. Do not calculate or guess.
If the result is empty, say that no data was found.

Example:
Question: Which city has the most sellers?
Columns: ['city', 'sellers']
Rows: [('Berlin', 120)]
Answer: Berlin has the most sellers, with 120.

Products have no names. If asked for a product name, return
product_id and the English category instead.
"""

def explain_answer(question, columns, rows):
    result = f"Question: {question} \n Columns: {columns} \Rows: {rows[:20]}"
    respose = chat(
        model=MODEL,
        messages=[
            {"role":"system", "content":ANSWER_RULES},
            {"role":"user","content":result}
        ],
        think=False,
        options={"temperature":0}
    )
    return respose.message.content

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
