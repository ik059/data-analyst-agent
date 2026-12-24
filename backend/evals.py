from agent import ask
from db import run_query

# Each test is a question and the correct SQL, written by hand.
# The correct SQL must return exactly one value.
TESTS = [
    # Counting
    ("How many orders are there in total?",
     "SELECT COUNT(*) FROM orders"),
    ("How many orders were delivered?",
     "SELECT COUNT(*) FROM orders WHERE order_status = 'delivered'"),
    ("How many orders were canceled?",
     "SELECT COUNT(*) FROM orders WHERE order_status = 'canceled'"),
    ("How many orders have the status shipped?",
     "SELECT COUNT(*) FROM orders WHERE order_status = 'shipped'"),
    ("How many products are there?",
     "SELECT COUNT(*) FROM products"),
    ("How many different customers are there?",
     "SELECT COUNT(DISTINCT customer_unique_id) FROM customers"),
    ("How many different customers are from the state RJ?",
     "SELECT COUNT(DISTINCT customer_unique_id) FROM customers WHERE customer_state = 'RJ'"),

    # Dates
    ("How many orders were placed in 2017?",
     """SELECT COUNT(*) FROM orders
        WHERE order_purchase_timestamp >= '2017-01-01'
          AND order_purchase_timestamp < '2018-01-01'"""),
    ("How many orders were placed in November 2017?",
     """SELECT COUNT(*) FROM orders
        WHERE order_purchase_timestamp >= '2017-11-01'
          AND order_purchase_timestamp < '2017-12-01'"""),
    ("How many orders arrived in November 2017?",
     """SELECT COUNT(*) FROM orders
        WHERE order_delivered_customer_date >= '2017-11-01'
          AND order_delivered_customer_date < '2017-12-01'"""),

    # Money
    ("What is the total revenue?",
     "SELECT SUM(price) FROM order_items"),
    ("What is the average price of a sold item?",
     "SELECT AVG(price) FROM order_items"),
    ("What is the highest price of a sold item?",
     "SELECT MAX(price) FROM order_items"),
    ("How much freight was paid in total?",
     "SELECT SUM(freight_value) FROM order_items"),

    # Top lists
    ("Which state has the most customers?",
     """SELECT customer_state FROM customers
        GROUP BY customer_state
        ORDER BY COUNT(DISTINCT customer_unique_id) DESC LIMIT 1"""),
    ("Which city has the most customers?",
     """SELECT customer_city FROM customers
        GROUP BY customer_city
        ORDER BY COUNT(DISTINCT customer_unique_id) DESC LIMIT 1"""),
    ("Which product made the most revenue?",
     """SELECT product_id FROM order_items
        GROUP BY product_id
        ORDER BY SUM(price) DESC LIMIT 1"""),

    # Joins
    ("What was the revenue of orders placed in 2017?",
     """SELECT SUM(oi.price)
        FROM order_items oi
        JOIN orders o ON o.order_id = oi.order_id
        WHERE o.order_purchase_timestamp >= '2017-01-01'
          AND o.order_purchase_timestamp < '2018-01-01'"""),
    ("How many products are in the English category health_beauty?",
     """SELECT COUNT(*)
        FROM products p
        JOIN category_translation t
          ON t.product_category_name = p.product_category_name
        WHERE t.product_category_name_english = 'health_beauty'"""),
    ("Which product category has the highest revenue, in English?",
     """SELECT t.product_category_name_english
        FROM order_items oi
        JOIN products p ON p.product_id = oi.product_id
        JOIN category_translation t
          ON t.product_category_name = p.product_category_name
        GROUP BY t.product_category_name_english
        ORDER BY SUM(oi.price) DESC LIMIT 1"""),
]


def same(value, expected):
    try:
        return abs(float(value) - float(expected)) < 0.01
    except (TypeError, ValueError):
        return str(value) == str(expected)


def run_evals():
    passed = 0
    for question, correct_sql in TESTS:
        _, correct_rows = run_query(correct_sql)
        expected = correct_rows[0][0]
        try:
            sql, _, rows = ask(question)
        except RuntimeError as error:
            print(f"FAIL  {question}\n      {error}")
            continue

        if rows and any(same(value, expected) for value in rows[0]):
            passed += 1
            print(f"PASS  {question}")
        else:
            print(f"FAIL  {question}\n      expected {expected}, got {rows[:1]}\n      {sql}")

    print(f"\n{passed} of {len(TESTS)} passed ({passed / len(TESTS):.0%})")

def same(value, expected):
    try:
        return abs(float(value) - float(expected)) < 0.01
    except (TypeError, ValueError):
        return str(value) == str(expected)

if __name__ == "__main__":
    run_evals()
