import os
import sqlparse
import re
from dotenv import load_dotenv
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from database import engine, get_schema
from groq import Groq

# Load env variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def clean_sql_output(response_text):
    cleaned_query = re.sub(r"'''sql\n(.*?)\n'''", r'\1', response_text, flags=re.DOTALL)
    sql_match = re.search(r"SELECT.*?;", cleaned_query, re.DOTALL | re.IGNORECASE)
    return sql_match.group(0).strip() if sql_match else cleaned_query.strip()


def validate_sql_query(query):
    try:
        parsed = sqlparse.parse(query)
        if not parsed:
            return False, "Invalid SQL syntax"
        return True, ""
    except Exception as e:
        return False, str(e)


def generate_sql_query(nl_query):
    """Convert natural language → SQL using GROQ (FREE)"""

    schema = get_schema()

    schema_text = "\n".join([
        f"Table: {table}\nColumns: {', '.join([col[0] for col in cols])}"
        for table, cols in schema.items()
    ])

    prompt = f"""
You are an SQL expert. Convert the following natural language query into an optimized SQL query.
Only return SQL query. No explanation.

Database Schema:
{schema_text}

User Request: {nl_query}

SQL Query:
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": "You are an SQL expert."},
                {"role": "user", "content": prompt}
            ]
        )

        raw_sql = response.choices[0].message.content.strip()

        clean_query = clean_sql_output(raw_sql)
        return clean_query

    except Exception as e:
        print("Error generating SQL query:", str(e))
        return None


def suggest_indexes(sql_query):
    try:
        with engine.connect() as conn:
            explain_query = f"EXPLAIN {sql_query}"
            result = conn.execute(text(explain_query))
            explain_output = result.fetchall()

        print("\nQuery Execution Plan:")
        for row in explain_output:
            print(row)

        return "Consider adding an index on WHERE columns."

    except Exception as e:
        return f"Could not generate execution plan: {str(e)}"


def execute__query(sql_query):
    is_valid, error_message = validate_sql_query(sql_query)

    if not is_valid:
        print("SQL Validation Error:", error_message)
        return None

    try:
        with engine.connect() as conn:
            result = conn.execute(text(sql_query))

            # ✅ Convert result to JSON-serializable format
            columns = result.keys()
            fetched_results = [
                dict(zip(columns, row)) for row in result.fetchall()
            ]

        index_suggestions = suggest_indexes(sql_query)

        return {
            "results": fetched_results,
            "optimization_tips": index_suggestions
        }

    except SQLAlchemyError as e:
        print("Database Error:", str(e))
        return None

if __name__ == "__main__":
    user_input = input("Enter your natural language query: ")

    sql_query = generate_sql_query(user_input)

    if sql_query:
        print("\nGenerated SQL Query:\n", sql_query)

        execution_result = execute__query(sql_query)

        if execution_result:
            print("\nQuery Results:\n")
            for row in execution_result["results"]:
                print(row)

            print("\nOptimization Tips:", execution_result["optimization_tips"])
        else:
            print("Failed to execute the query.")