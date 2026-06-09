import os
from google import genai
import pandas as pd
import sqlite3

class Text2SQLEngine:
    def __init__(self):
        self.client = genai.Client(api_key=os.environ.get("GOOGLE_API_KEY"))
        self.schema = "Customers(id, name, ...), Products(...), Orders(...)" # Shortened for brevity

    def generate_and_execute(self, nl_query, db_path="ecommerce.db"):
        prompt = f"Convert to SQLite: {nl_query}. Schema: {self.schema}. Return only SQL."
        sql = self.client.models.generate_content(model='gemini-2.5-flash', contents=prompt).text.replace('```sql', '').replace('```', '').strip()

        conn = sqlite3.connect(db_path)
        df = pd.read_sql_query(sql, conn)
        conn.close()
        return sql, df