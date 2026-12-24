import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).parent.parent/"logs/questions.jsonl"

def log_attempt(question, attempt, sql, error=None):
    entry = {
        "time":datetime.now().isoformat(timespec='seconds'),
        "question": question,
        "attempt": attempt,
        "sql":sql,
        "success": error is None,
        "error": None if error is None else str(error)
    }
    LOG_FILE.parent.mkdir(exist_ok=True)
    with LOG_FILE.open('a', encoding='utf-8') as file:
        file.write(json.dumps(entry,ensure_ascii=False)+"\n")
