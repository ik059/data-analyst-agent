from db import run_query

COLUMNS_SQL = """
SELECT table_name, column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'public'
ORDER BY table_name, ordinal_position
"""

KEY_SQL = """
SELECT conrelid::regclass::text, pg_get_constraintdef(oid)
FROM pg_constraint
WHERE contype = 'f'
"""

def get_schema():
    tables = {}
    _, rows = run_query(COLUMNS_SQL)
    for table, column, data_type in rows:
        tables.setdefault(table, []).append(f"{column} {data_type}")

    lines = []
    for table, columns in tables.items():
        lines.append(f"{table}({', '.join(columns)})")

    _, keys = run_query(KEY_SQL)
    for table, rule in keys:
        lines.append(f"{table}: {rule}")

    return "\n".join(lines)

if __name__ == "__main__":
    print(get_schema())