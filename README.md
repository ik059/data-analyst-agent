# data-analyst-agent

I'm building this to learn applied AI. You ask a question in plain English, a local LLM writes the SQL, and the answer comes from a real PostgreSQL database.

For example: "How many orders were delivered?" gives 96478.

The data is the [Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), about 100k real orders from a Brazilian online shop.

## What I used

Python, PostgreSQL in Docker, and Ollama with qwen3. Everything runs on my laptop.

The AI connects with a read-only user, so it can't delete my tables :)

## Run it

You need Docker, Ollama, a `.env` file with your passwords, and the Olist tables loaded into the database.

```bash
docker compose up -d
pip install -r requirements.txt
python backend/agent.py
```

## Still to do

- check the SQL before running it
- let the agent fix its own mistakes
- a simple web page to ask questions