from agent import ask

TESTS = [
    ("How many orders are there in total?", 99441),
    ("How many orders were delivered?", 96478),
    ("How many orders were canceled?", 625),
    ("How many products are there?", 32951),
    ("Which state has the most customers?", "SP"),
    ("Which product category has the highest revenue, in English?", "health_beauty"),
]


def run_evals():
    passed = 0
    for question, expected in TESTS:
        try:
            sql, columns, rows = ask(question)
        except RuntimeError as error:
            print(f"FAIL  {question}\n      {error}")
            continue

        if rows and expected in rows[0]:
            passed += 1
            print(f"PASS  {question}")
        else:
            print(f"FAIL  {question}\n      expected {expected}, got {rows[:1]}\n      {sql}")

    print(f"\n{passed} of {len(TESTS)} passed")


if __name__ == "__main__":
    run_evals()