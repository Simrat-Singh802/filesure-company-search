# FileSure – Company Search

FileSure is a web-based company search application built using Python and Flask. It allows users to search company records using company names, previous names, or company registration numbers.

The application uses fuzzy string matching to handle spelling mistakes and provides filters to narrow down search results.

## Features

- Search by current company name.
- Search by previous company name.
- Search using company registration number.
- Fuzzy matching to handle spelling mistakes.
- Filter companies by state and company status.
- Display relevant company details.
- Helpful messages for empty or unsuccessful searches.
- Responsive interface for desktop and mobile devices.

## Tech Stack

- **Backend:** Python, Flask
- **Data Processing:** Pandas
- **Fuzzy Search:** RapidFuzz
- **Frontend:** HTML, CSS, JavaScript
- **Dataset:** CSV

## Project Structure

```text
filesure-company-search/
├── static/
│   ├── script.js
│   └── style.css
├── templates/
│   └── index.html
├── app.py
├── search_engine.py
├── companies.csv
├── requirements.txt
├── test_all_companies.py
├── test_api.py
├── test_filters.py
├── test_search.py
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/filesure-company-search.git
cd filesure-company-search
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open the application at:

`http://127.0.0.1:5000`

## Testing

Run the test scripts:

```bash
python test_search.py
python test_all_companies.py
python test_filters.py
python test_api.py
```
## Live Demo

https://filesure-company-search-1.onrender.com

## Dataset

The application uses a CSV dataset containing company records with fields such as company number, company name, previous name, state, incorporation date, company status, and paid-up capital.

## Author

Simrat Singh