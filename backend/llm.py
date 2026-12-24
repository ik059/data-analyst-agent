from ollama import chat

from schema import get_schema

MODEL = "qwen3:8b"

RULES = """You write PostgreSQL queries for an online shop.
Return only one SELECT query, with no explanation.
Use only the tables and columns in the schema.
Join only the tables that the question needs.

Meanings:
- Revenue or sales: SUM(price) from order_items, without freight_value.
- Number of customers: COUNT(DISTINCT customer_unique_id).
- Products have no names. Use product_id and the English category.
- English category: join category_translation on product_category_name.
- order_status is one of: delivered, shipped, canceled, unavailable,
  invoiced, processing, created, approved.

Dates:
- Orders in a period: filter on order_purchase_timestamp.
- Delivered or arrived in a period: filter on order_delivered_customer_date.
- Delivered without a period: use order_status = 'delivered'.
- Per month: use DATE_TRUNC('month', ...)::date.

Results:
- Return the name together with its number, not only one of them.
- For questions about status, count the orders per order_status.
- List single orders only if the user asks for a list.

Schema:
"""

ANSWER_RULES = """Answer the question in one or two full, short sentences.
Include the names and the numbers from the result.
Use only values from the result. Do not calculate or guess.
If there are many rows, name only the most important one. The user also
sees a table.
Money is in Brazilian reais, written like R$ 120.50.
The data covers September 2016 to October 2018. If the result is empty or
0 and the question is about another time, say that.

Example:
Question: Which city has the most sellers?
Columns: ['city', 'sellers']
Rows: [('Berlin', 120)]
Answer: Berlin has the most sellers, with 120."""

def explain_answer(question, columns, rows):
    clean_rows = [[str(value) for value in row] for row in rows[:20]]
    result = f"Question: {question}\nColumns: {columns}\nRows: {clean_rows}"
    response = chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": ANSWER_RULES},
            {"role": "user", "content": result},
        ],
        think=False,
        options={"temperature": 0},
    )
    return response.message.content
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
