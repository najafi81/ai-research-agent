# AI Research Agent with Python

A Python automation project that searches, summarizes, and generates reports from various research sources. The system can use Mock AI for demonstration or connect to real AI models for structured summaries.

---

## Features

- Search research sources (TXT, CSV, PDF)
- Summarize content using Mock AI or real AI
- Generate structured report in Excel
- Automation workflow
- Error handling

---

## Technologies Used

- Python
- Pandas
- OpenPyXL
- PyPDF2
- python-dotenv
- Git & GitHub
- Mock AI Logic

---

## Project Structure

```text
ai-research-agent/
├── data/research_sources/
│   ├── file1.txt
│   ├── file2.csv
│   └── file3.pdf
├── output/
│   └── research_report.xlsx
├── screenshots/
│   ├── program-run.png
│   └── output-report.png
├── main.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/najafi81/ai-research-agent.git
```

Go to project directory:

```bash
cd ai-research-agent
```

Create virtual environment:

```bash
python3 -m venv venv
```

Activate virtual environment:

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Input Data

Place your research source files in:

```text
data/research_sources/
```

Supported formats:

- TXT
- CSV (with headers)
- PDF (mock extraction)

---

## Usage

Run the program:

```bash
python3 main.py
```

- Program will read files from `data/research_sources/`  
- Summarize content (Mock AI currently)  
- Generate report in `output/research_report.xlsx`

---

## Output Report

Columns in Excel:

| Title | Source | Summary | Key Points | Recommendations |
|---|---|---|---|---|

File location:

```text
output/research_report.xlsx
```

---

## Screenshots

### Program Execution

![Program Run](screenshots/program-run.png)

### Output Report

![Output Report](screenshots/output-report.png)

---

## Security Notes

Do not upload `.env` or temporary files to GitHub:

```text
.env
venv/
__pycache__/
*.docx
```

---

## Future Improvements

- Real AI integration for summaries
- Multi-page PDF support
- Auto-generated dashboards
- Email reporting for research
- Use embeddings for search
- RAG (retrieval-augmented generation) integration

---

## Author

Meisam

GitHub:
https://github.com/najafi81
