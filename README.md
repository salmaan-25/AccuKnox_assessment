# Python Data & SQLite Assessment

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

```bash
python task1_books.py
```

### 2. Student Test Scores Visualization (`task2_student_scores.py`)
Fetches student score records from the configured MockAPI REST endpoint, computes the average score, and creates a bar chart (`student_scores.png`).

```bash
python task2_student_scores.py
```

*(Sample payload structure is included in `sample_students.json` if you want to swap in your own `mockapi.io` endpoint via `API_URL`.)*

### 3. CSV Import to SQLite (`task3_csv_import.py`)
Reads user records (`name`, `email`) from `users.csv`, resets and populates the `users` table in `users.db`, and prints the stored rows.

```bash
python task3_csv_import.py
```
