# 🍺 Open Brewery ETL Pipeline
 
An automated ETL pipeline that extracts brewery data from the Open Brewery DB API, transforms it, and loads it into a PostgreSQL database using bulk COPY for high performance.
 
---
 
## 🚀 Overview
 
This pipeline fetches This pipeline fetched **9,559 brewery** records across **192 non-empty** pages before stopping when the next page returned no data
using pagination, transforms the raw nested data into a clean structured format, and loads it into PostgreSQL in seconds using PostgreSQL's native `COPY` command instead of row-by-row inserts.
 
---
 
## ⚙️ Tech Stack
 
| Tool | Purpose |
|------|---------|
| Python 3.14 | Core language |
| Requests | Fetching data from API |
| Pandas | Data transformation |
| SQLAlchemy | Database connection |
| psycopg2 | PostgreSQL driver |
| Docker | Running PostgreSQL locally |
 
---
 
## 🏗️ Project Structure
 
```
openbrewery_etl/
├── src/
│   ├── extract.py       ← Fetches all pages from API
│   ├── transform.py     ← Cleans and structures raw data
│   ├── load.py          ← Creates table and loads via COPY
│   └── utils/
│       └── logger.py    ← Centralized logging setup
├── logs/
│   └── app.log
├── docker-compose.yml
├── main.py
└── .env
```
 
---
 
## 🔄 How It Works
 
```
Extract → Transform → Load
```
 
1. **Extract** — Paginates through the API (50 records/page) until no more data
2. **Transform** — Flattens nested address fields, cleans and structures each record
3. **Load** — Creates the table if it doesn't exist, then bulk loads via PostgreSQL `COPY`
---
 
## ⚡ Why COPY Instead of INSERT?
 
| Method | 9,559 rows |
|--------|-----------|
| `to_sql` (row by row) | ~minutes |
| `COPY` (bulk) | ~seconds ✅ |
 
`COPY` streams the entire DataFrame as CSV directly into PostgreSQL — far faster than individual inserts.
 
---
 
## 🛠️ How to Run
 
### 1. Clone the repo
```bash
git clone https://github.com/oussama259796/openbrewery-etl.git
cd openbrewery-etl
```
 
### 2. Set up environment
```bash
cp .env.example .env
```
 
Add your database credentials to `.env`:
```
DATABASE_URL=postgresql://user:password@localhost:5432/breweries_db
```
 
### 3. Start PostgreSQL
```bash
docker compose up -d
```
 
### 4. Install dependencies
```bash
uv sync
```
 
### 5. Run the pipeline
```bash
uv run main.py
```
 
---
 
## 📊 Output
 
```
9,559 breweries loaded into PostgreSQL
```
 
| Column | Type |
|--------|------|
| id | VARCHAR |
| name | VARCHAR |
| address | VARCHAR |
| brewery_type | VARCHAR |
| city | VARCHAR |
| state_province | VARCHAR |
| country | VARCHAR |
 