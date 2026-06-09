# Natural Language to SQL (Text2SQL) Engine

An AI-driven data retrieval pipeline that translates natural language queries into executable SQLite statements, enabling intuitive data exploration without requiring SQL expertise.

## Key Features
- **NL2SQL Translation:** Leverages `gemini-2.5-flash` and advanced prompt engineering to accurately interpret user intent and map it to relational database schemas.
- **Relational Data Pipeline:** Automatically processes, cleans, and loads raw CSV data into a structured SQLite relational database (`customers`, `products`, `orders`).
- **Automated Execution:** Seamlessly bridges LLM generation with database querying to return structured dataframes.

## Quick Start
1. Install dependencies: `pip install -r requirements.txt`
2. Set your API Key: `export GOOGLE_API_KEY="your_api_key"`
3. Run the application: `python app.py`