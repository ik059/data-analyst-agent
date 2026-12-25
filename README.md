# Talk to Your Data

Ask a question about an online shop in plain English. You get a short answer, a table, a chart and the SQL behind it.

![Demo](docs/demo.gif)

I built this to learn how AI agents work beyond a simple chat: how to give a model access to real data without letting it break anything, and how to measure whether its answers are right.

It runs on your own computer with a local model, so there are no API keys and no costs. The data is the [Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), about 100,000 real, anonymised orders from Brazil.

## How it works

```mermaid
flowchart TD
    A["Question on the web page"] --> B["FastAPI"]
    B --> C["Local model writes SQL"]
    C --> D["Guard: one SELECT, max 100 rows"]
    D --> E["PostgreSQL, read-only user"]
    D -- "blocked" --> C
    E -- "error, up to 3 tries" --> C
    E --> F["Model explains the result"]
    F --> G["Answer, chart, table and SQL"]
```

1. The model gets the question and the database schema, but no rows, and writes a query.
2. The guard checks the query before it runs.
3. If the query is blocked or fails, the model sees the error and tries again, up to 3 tries in total.
4. The model turns the result into one or two sentences.

Every try is saved in `logs/questions.jsonl` with its SQL and whether it worked.

**Built with:** Python, FastAPI, PostgreSQL, Ollama (`qwen3:8b`), sqlglot, Vue, TypeScript, Chart.js and Docker Compose.

## Keeping the data safe

A prompt like "never delete anything" is not real protection, so there are two layers that don't depend on the model:

- **In the code:** sqlglot parses the query. Only a single `SELECT` gets through, with a limit of 100 rows.
- **In the database:** the agent connects as `ai_reader`, a user that can only read. Its queries stop after 5 seconds.

When I asked it to "DELETE the orders", it was blocked three times and gave up.

## Does it get the answers right?

**20 of 20 test questions passed** with `qwen3:8b`. Each question has a correct query written by hand. The test runs both queries and compares the results, not the SQL text, because two different queries can both be right.

![Test results](docs/evals.png)

I improved the prompt while working with similar questions, so this doesn't mean 100% in real use. The tests also check the data, not the wording of the final sentence.

## Run it yourself

I've only run this on a Mac. You need [Docker Desktop](https://www.docker.com/products/docker-desktop/), [Ollama](https://ollama.com) and enough memory for the model (16 GB is comfortable).

1. **Get the code and the model:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/data-analyst-agent.git
   cd data-analyst-agent
   ollama pull qwen3:8b
   ```
2. **Get the data.** Download it from [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and put the CSV files in a folder called `data`. Do this before the first start.
3. **Set your passwords:**
   ```bash
   cp .env.example .env
   ```
   Then open `.env` and change both passwords.
4. **Start it:**
   ```bash
   docker compose up -d --build
   ```
   Open [localhost:8080](http://localhost:8080). The first start takes longer, because the database loads the data.

**The database has no tables?** The CSV files were probably missing on the first start. Add them, then run `docker compose down -v` and start again. This deletes the project's database and builds a new one.

**Run the tests** while the database is running:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python backend/evals.py
```

## What it can't do yet

- **Unclear questions** can go wrong. "Orders in November" could mean placed or delivered in November.
- **Wrong but valid SQL** isn't noticed. The agent only corrects itself after an error, which is why the page always shows the query.
- **No follow-up questions.** "And in 2018?" doesn't work, because each question starts fresh.
- **Only part of the dataset is loaded.** Sellers, payments and reviews are missing.
- **Products have no names** in this dataset, so answers show their ID or category.

## Next

- Remember the conversation, so follow-up questions work
- Test it on new questions that the prompt was never tuned for
- Load the other tables
