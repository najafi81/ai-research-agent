import os
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# Path to input research sources folder
INPUT_FOLDER = "data/research_sources"
# Path to output Excel file
OUTPUT_FILE = "output/research_report.xlsx"

def load_sources(input_folder):
    """Load all research source files (txt, csv, pdf)"""
    rows = []
    for fname in os.listdir(input_folder):
        path = os.path.join(input_folder, fname)
        if fname.endswith(".txt"):
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()
        elif fname.endswith(".csv"):
            # Read CSV as text for mock AI
            df = pd.read_csv(path)
            text = df.to_string()
        elif fname.endswith(".pdf"):
            # Mock PDF extraction
            text = f"Mock text extracted from {fname}"
        else:
            continue
        rows.append({"source": fname, "text": text})
    return rows


def mock_summarize(text):
    """Mock AI summarization for research sources"""
    summary = text[:100] + "..."  # Short summary
    key_points = "Key points placeholder"
    recommendations = "Recommendations placeholder"
    return summary, key_points, recommendations


def generate_report(sources):
    """Generate Excel report from sources with mock AI"""
    report_rows = []
    for item in sources:
        summary, key_points, recommendations = mock_summarize(item["text"])
        report_rows.append({
            "Title": f"Analysis of {item['source']}",
            "Source": item["source"],
            "Summary": summary,
            "Key Points": key_points,
            "Recommendations": recommendations
        })

    df = pd.DataFrame(report_rows)
    os.makedirs("output", exist_ok=True)
    df.to_excel(OUTPUT_FILE, index=False)
    print(f"Research report generated: {OUTPUT_FILE}")


def main():
    """Main workflow for AI Research Agent"""
    sources = load_sources(INPUT_FOLDER)
    generate_report(sources)


if __name__ == "__main__":
    main()
