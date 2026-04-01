# 🤖 Agentic AI SQL Assistant (Groq + FastAPI + Streamlit)

## 📌 Overview

The **Agentic AI SQL Assistant** enables users to query databases using natural language. The system converts user queries into SQL using an LLM, validates them, executes them, and displays results via an interactive UI.

This project follows a **backend + frontend architecture**:

* ⚙️ Backend: FastAPI (API layer)
* 🖥️ Frontend: Streamlit (UI)
* ⚡ LLM: Groq API for fast inference

---

## 🏗️ Architecture

User → Streamlit UI → FastAPI API → Groq LLM → Database → Response 

---

## 🎯 Key Features

* 🔍 Natural Language → SQL conversion
* ⚡ Fast inference using Groq
* ✅ SQL validation before execution
* 📊 Query execution with optimization tips
* 🔗 API-based architecture (FastAPI)
* 🖥️ Interactive UI with Streamlit

---

## 🛠️ Tech Stack

* **Python**
* **PostgreSQL**
* **SQLAlchemy**
* **Groq API (LLM)**
* **FastAPI**
* **Streamlit**

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash id="g4s8tt"
git clone repo
```

### 2️⃣ Create virtual environment

```bash id="bxpnye"
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash id="7sv3o8"
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file:

```id="4b2twk"
GROQ_API_KEY=your_groq_api_key
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
```

> ⚠️ Do NOT push `.env` to GitHub

---

## ▶️ Running the Application

### Step 1: Start FastAPI backend

```bash id="0o4a5l"
python app.py
```

Or using uvicorn:

```bash id="4r9c6w"
uvicorn app:app --reload
```

API will run at:

```id="3g2l6h"
http://127.0.0.1:8000/docs
```

---

### Step 2: Start Streamlit UI

```bash id="0c5rwd"
streamlit run ui.py
```

UI will open at:

```id="p8gx3f"
http://localhost:8501
```

---

## 📡 API Endpoints

### 1️⃣ Generate SQL

```
POST /generate-sql/
```

Request:

```json id="w2ppvv"
{
  "query": "Show top 5 employees by salary"
}
```

---

### 2️⃣ Execute SQL

```
POST /execute-sql/
```

Request:

```json id="c8yzj2"
{
  "query": "SELECT * FROM employees LIMIT 5;"
}
```

---

## 📂 Project Structure

```id="8x5y1u"
project/
│── app.py                 # FastAPI backend
│── ui.py                  # Streamlit frontend
│── query_generator.py     # LLM-based SQL generation
│── database.py            # DB connection & execution
│── requirements.txt
│── .env                   # Environment variables (ignored)
│── README.md
```

---

## ⚡ How It Works

1. User enters query in Streamlit UI
2. UI sends request to FastAPI
3. FastAPI calls Groq LLM to generate SQL
4. SQL is validated and executed
5. Results + optimization tips returned to UI

---

## ⚠️ Current Limitations

* ❌ No database schema awareness
* ❌ Requires somewhat accurate table/column names
* ❌ May generate incorrect queries if schema is unknown

---

## 🚧 Future Improvements

* 📚 **Schema Awareness**
  Provide table & column metadata to improve accuracy

* 🔍 **Fuzzy Matching**
  Map user input to actual schema even if names are approximate

* 🖥️ **Schema Viewer in UI**
  Display database structure inside Streamlit

* 🔗 **Hybrid UI + AI Approach**
  Combine schema exploration with AI assistance

* 🧠 **Context-Aware Query Generation**
  Improve reliability using database-aware prompting

---

## 🔒 Security Best Practices

* Never expose `GROQ_API_KEY`
* Add `.env` to `.gitignore`
* Block destructive SQL queries (DROP, DELETE without filters)

---

## 🤝 Contributing

Pull requests are welcome!

---

## 💡 Author

**Vaibhav Gautam**
