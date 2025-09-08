# Databricks SQL Chatbot (LangChain + OpenAI)

A CLI chatbot that lets you ask questions about your Databricks tables in natural language. It uses:

- SQLAlchemy + Databricks SQL connector for DB access (centralized in `conn.py`)
- LangChain SQLDatabase toolkit to expose the schema
- OpenAI Chat model (default: `gpt-4o`) for reasoning and SQL generation

## Setup

1. Create a virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file with your credentials (example keys below):

```dotenv
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o

DATABRICKS_SERVER_HOST=dbc-xxxx.cloud.databricks.com
DATABRICKS_HTTP_PATH=/sql/1.0/warehouses/xxxxxxxxxxxx
DATABRICKS_ACCESS_TOKEN=dapixxxxxxxxxxxxxxxxxxxxxxxx
CATALOG_NAME=sales
SCHEMA_NAME=default
```

All of the above are required by the current connection string in `conn.py`.

## How it works

- `conn.py` builds a SQLAlchemy engine using a Databricks URL and returns a shared engine.
- `get_sqldb()` exposes a LangChain `SQLDatabase` bound to that engine.
- `chatbot.py` creates a LangChain SQL agent with `ChatOpenAI` and `SQLDatabase` and runs a simple REPL.

## Run

Start the chatbot:

```bash
python chatbot.py
```

Then type questions like:

- List tables in my schema
- What are the top 5 customers by total spend?
- Show total orders per month this yea
