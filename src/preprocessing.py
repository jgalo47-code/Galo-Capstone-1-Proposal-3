"""Preprocessing for the Classroom Cleanliness Survey (Google Forms export).

Usage:
    python src/preprocessing.py data/raw/responses.xlsx data/processed/clean.csv
"""
import re
import sys

import pandas as pd

COLS = [
    "Timestamp", "College", "Year_Level", "Classroom_Building", "Usage_Frequency",
    "Overall_Rating",
    "Cond_Floors", "Cond_Furniture", "Cond_Board", "Cond_Trash_Bins",
    "Cond_Environment", "Cond_Windows_Walls",
    "Waste_Disposal", "Waste_Bins_Accessible", "Waste_Collected", "Odor_Free",
    "Pest_Free", "Lights_Fans_OK", "Floors_Ceilings_OK", "Desks_Chairs_Safe",
    "Waste_Enough_Bins", "Damage_Reported",
    "Cleaning_Observed", "Dirty_Noticed_When", "Common_Problem", "Report_Frequency",
    "Problem_Text", "Suggestion_Text", "Digital_Helpful", "Desired_Feature",
]
COND = COLS[6:12]
ITEMS = COLS[12:22]


def standardize_building(label: str) -> str:
    """'CEIT', 'CEIT Building', 'CEIT BUILDING ' -> 'CEIT'. Room codes are kept."""
    s = re.sub(r"\s+", " ", str(label).strip().upper())
    return re.sub(r"\s*BUILDING$", "", s)


def overall_class(r: float) -> str:
    return "Low" if r <= 2 else "Average" if r == 3 else "High"


def preprocess(path: str) -> pd.DataFrame:
    df = pd.read_excel(path)
    df.columns = COLS  # Google Forms question text -> short names (same order as the form)
    df = df.drop_duplicates()

    for c in COND:  # "3 Average" -> 3
        df[c] = df[c].astype(str).str.extract(r"(\d)")[0].astype(float)
    for c in ITEMS + ["Overall_Rating"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")

    rated = COND + ITEMS + ["Overall_Rating"]
    df = df.dropna(subset=rated)
    df = df[df[rated].apply(lambda s: s.between(1, 5)).all(axis=1)]

    df["Classroom_Building"] = df["Classroom_Building"].map(standardize_building)
    df["Condition_Score"] = df[COND + ITEMS].mean(axis=1).round(2)
    df["Overall_Class"] = df["Overall_Rating"].map(overall_class)

    df.insert(0, "Respondent_ID", [f"R{i:03d}" for i in range(1, len(df) + 1)])
    return df.reset_index(drop=True)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python src/preprocessing.py <responses.xlsx> <output.csv>\n"
                 "(This is a command-line script. To launch the dashboard use: streamlit run src/app.py)")
    src, dst = sys.argv[1], sys.argv[2]
    out = preprocess(src)
    out.to_csv(dst, index=False)
    print(f"Saved {len(out)} rows to {dst}")
