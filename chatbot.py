"""LangChain SQL chatbot for Databricks.
"""

import os

from dotenv import load_dotenv
from conn import get_sqldb
from langchain_openai import ChatOpenAI
from langchain.agents import AgentType
from langchain_community.agent_toolkits import create_sql_agent


def main() -> None:
    load_dotenv()

    # LLM
    api_key = os.getenv("OPENAI_API_KEY")
    llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o"), temperature=0)

    # DB via conn.py
    db = get_sqldb()

    # Agent
    agent = create_sql_agent(llm=llm, db=db, agent_type=AgentType.OPENAI_FUNCTIONS, verbose=True)

    print("SQL Chatbot ready. Type 'exit' to quit.")
    while True:
        try:
            q = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break
        if not q:
            continue
        if q.lower() in {"exit", "quit"}:
            print("Bye.")
            break
        try:
            ans = agent.run(q)
            print(f"Assistant: {ans}")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
