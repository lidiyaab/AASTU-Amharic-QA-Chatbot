"""Reproduce initial Google Forms extraction from a PRIVATE CSV or ZIP export.
Usage: python scripts/extract_questions.py private_export.zip private_cleaned.csv
Manually review consent, authorship and privacy before distributing output.
"""
import argparse
import zipfile
import pandas as pd
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("input", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
if args.input.suffix.lower() == ".zip":
    with zipfile.ZipFile(args.input) as z:
        members = [n for n in z.namelist() if n.lower().endswith(".csv")]
        if len(members) != 1:
            raise ValueError("ZIP must contain exactly one survey CSV")
        with z.open(members[0]) as f:
            df = pd.read_csv(f)
else:
    df = pd.read_csv(args.input)
if len(df.columns) < 7:
    raise ValueError("Expected original Google Forms layout")
question_columns = {
    df.columns[2]: "Registration",
    df.columns[3]: "Dormitory",
    df.columns[4]: "Examinations",
    df.columns[5]: "Admission",
    df.columns[6]: "Other Services"
}

records = []

for column, category in question_columns.items():
    for question in df[column].dropna():
        records.append({
            "question": str(question).strip(),
            "category": category,
            "source": "Student Survey"
        })

questions_df = pd.DataFrame(records)


before = len(questions_df)

# Remove empty questions
questions_df = questions_df[
    questions_df["question"].str.strip() != ""
].copy()

# Create a temporary column for duplicate checking
questions_df["normalized_question"] = (
    questions_df["question"]
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

# Remove exact duplicate questions
questions_df = questions_df.drop_duplicates(
    subset=["normalized_question"]
)

questions_df = questions_df.drop(
    columns=["normalized_question"]
)

questions_df = questions_df.reset_index(drop=True)


questions_df.to_csv(args.output,index=False,encoding="utf-8-sig")
print(f"Extracted {before}; retained {len(questions_df)}. Review privately.")
