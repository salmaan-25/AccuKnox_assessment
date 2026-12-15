# Python Data & SQLite Assessment

> [!IMPORTANT]
> **Assessment Answers & Documentation:** All written assessment answers are included in [`AI SECURITY ENGINEER TRAINEE.docx`](./AI%20SECURITY%20ENGINEER%20TRAINEE.docx) in the root of this repository.

Three standalone Python scripts covering API retrieval, data visualization, and CSV-to-SQLite import.

## Setup

Create and activate a virtual environment, then install the dependencies from the project root:

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Scripts

### 1. Book API Retrieval & SQLite Storage (`task1_books.py`)
Fetches 10 books from the Open Library Search API, stores `title`, `author`, and `publication_year` in `books.db`, and prints the saved records.

**Implementation:**
- Sends a `GET` request via `requests` to Open Library (`q=python programming&limit=10`) and checks for HTTP `200`.
- Extracts `title`, the primary author from `author_name`, and `first_publish_year` from each item in `docs`.
- Connects to `books.db` using `sqlite3`, ensures the `books` table exists, clears old rows (`DELETE FROM books`), inserts the new records with parameterized SQL, and prints `title | author | year`.

```bash
python task1_books.py
```

### 2. Student Test Scores Visualization (`task2_student_scores.py`)
Fetches student score records from the configured MockAPI REST endpoint, computes the average score, and creates a bar chart (`student_scores.png`).

**Implementation:**
- Fetches the JSON array of student records from `API_URL` using `requests.get` and verifies HTTP `200`.
- Collects student names and converts scores to `float`, then calculates `sum(scores) / len(scores)` and prints the average.
- Plots a bar chart with `matplotlib.pyplot`, overlays a dashed horizontal average line, saves the chart to `student_scores.png`, and opens the plot window.

```bash
python task2_student_scores.py
```

*(Sample payload structure is included in `sample_students.json` if you want to swap in your own `mockapi.io` endpoint via `API_URL`.)*

### 3. CSV Import to SQLite (`task3_csv_import.py`)
Reads user records (`name`, `email`) from `users.csv`, resets and populates the `users` table in `users.db`, and prints the stored rows.

**Implementation:**
- Connects to `users.db` via `sqlite3` and runs `DROP TABLE IF EXISTS users` followed by `CREATE TABLE users` (`id`, `name`, `email UNIQUE`) for a clean import on every run.
- Reads `users.csv` with `csv.DictReader`, trims whitespace from `name` and `email`, and inserts rows using `INSERT OR IGNORE` parameterized queries.
- Queries `SELECT id, name, email FROM users` and prints the imported records.

```bash
python task3_csv_import.py
```
