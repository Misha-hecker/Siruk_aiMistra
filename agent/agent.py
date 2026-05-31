import os

from openai import OpenAI

from src.mssql_mcp import MSSQLMCP


class SQLAgent:

    def __init__(self):

        self.db = MSSQLMCP()

        self.client = OpenAI(
            base_url=os.getenv("LMSTUDIO_URL"),
            api_key="lm-studio"
        )

        self.model = os.getenv("MODEL")

    def ask(self, question: str):

        schema = self.db.get_schema()

        prompt = f"""
You are SQL expert.

Database schema:

{schema}

Generate ONLY SQL Server query.
No explanations.
No markdown.

Question:
{question}
"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        sql = response.choices[0].message.content.strip()

        return sql

    def run(self, question: str):

        sql = self.ask(question)

        print("\nGenerated SQL:")
        print(sql)

        result = self.db.execute(sql)

        return result