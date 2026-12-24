import psycopg
from sqlglot.errors import SqlglotError
from db import run_query
from llm import generate_sql, explain_answer
from guard import check_sql

MAX_TRIES = 3

def clean_sql(text):
    text = text.strip()
    text = text.removeprefix("```sql").removeprefix("```")
    text = text.removesuffix("```")
    return text.strip()

def ask(question):
    feedback = ""
    for attempt in range(1, MAX_TRIES + 1):
        sql = clean_sql(generate_sql(question))
        try:
            safe_sql = check_sql(sql)
            columns, rows = run_query(safe_sql)
            return safe_sql, columns, rows
        except (ValueError, SqlglotError, psycopg.Error) as error:
            print(f"Trt {attempt} failed: {error}")
            feedback = f"\n\nYou last SQL: \n{sql}\n\nThe error: \n{error}\n\nFix the SQL"
            # return feedback
    raise RuntimeError("I couldn't answer the question")
  

# if __name__ == "__main__":
#     question = "Which product made the most revenue and name of the product?"
#     try:
#         sql, columns, rows = ask(question)
#         result = explain_answer(question, columns, rows)
#         print("A:",result)
#         print("SQL: ", sql)
#     except RuntimeError as error:
#         print(error)