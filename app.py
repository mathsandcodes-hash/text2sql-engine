from engine import Text2SQLEngine
import os

os.environ["GOOGLE_API_KEY"] = "YOUR_API_KEY"
engine = Text2SQLEngine()
sql, result = engine.generate_and_execute("Show me total sales by country")
print("Generated SQL:\n", sql)
print("Result:\n", result)