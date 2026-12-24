import sqlglot
from sqlglot import exp

MAX_ROWS = 100

def check_sql(sql):
    statements = sqlglot.parse(sql, read='postgres')
    if len(statements) != 1:
        raise ValueError("Only one query is allowed")
    query = statements[0]
    if not isinstance(query, exp.Query):
        raise ValueError("Only SELECT is allowed")
    if query.find(exp.Insert, exp.Update, exp.Delete):
        raise ValueError("The query tries to change data")

    sql = query.sql(dialect="postgres")
    return f"SELECT * FROM ({sql}) AS answer LIMIT {MAX_ROWS}"

