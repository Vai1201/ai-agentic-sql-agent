import streamlit as st
import requests

st.title("🧠 AI Powered SQL Query Generator")

# Input text box
query_input = st.text_area("Enter your natural language query here:")

# Generate SQL
if st.button("Generate SQL Query"):
    try:
        response = requests.post(
            "http://127.0.0.1:8000/generate-sql/",
            json={"query": query_input}
        )

        if response.status_code == 200:
            sql_query = response.json().get("sql_query", "Error generating SQL query.")
            st.code(sql_query, language="sql")

            # Store SQL query
            st.session_state["sql_query"] = sql_query
        else:
            st.error("Failed to generate SQL query")

    except Exception as e:
        st.error(f"Error: {e}")


# Execute SQL
if "sql_query" in st.session_state:
    if st.button("Execute SQL Query"):
        try:
            response = requests.post(
                "http://127.0.0.1:8000/execute-sql/",
                json={"query": st.session_state["sql_query"]}
            )

            if response.status_code == 200:
                data = response.json()

                results = data.get("results", [])
                optimization_tips = data.get("optimization_tips", "No optimization tips available.")

                st.subheader("Query Results:")
                st.write(results)

                st.subheader("Optimization Tips:")
                st.write(optimization_tips)
            else:
                st.error("Failed to execute SQL query")

        except Exception as e:
            st.error(f"Error: {e}")