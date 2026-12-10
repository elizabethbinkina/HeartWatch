"""Text cleaning and article preparation for HeartWatch."""
import re
import pandas as pd
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

CUSTOM_STOP_WORDS = set(ENGLISH_STOP_WORDS) | {
    "study", "studies", "results", "result", "method", "methods", "using",
    "used", "use", "conclusion", "conclusions", "background", "objective",
    "objectives", "purpose", "aim", "aims", "data", "analysis", "patients",
    "patient", "group", "groups", "significant", "associated", "may", "also",
}

def clean_text(text, remove_stopwords=True):
    """Lowercase, remove punctuation/digits, short tokens and stop words."""
    text = "" if pd.isna(text) else str(text)
    text = text.lower()
    tokens = re.findall(r"[a-z]{2,}", text)
    if remove_stopwords:
        tokens = [token for token in tokens if token not in CUSTOM_STOP_WORDS]
    return " ".join(tokens)

def prepare_articles(df):
    """Validate article fields and add SearchText and CleanText columns."""
    required = {"PMID", "Title", "Abstract"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    out = df.copy()
    for col in ["Title", "Abstract", "Authors", "Journal", "Year", "Category"]:
        if col not in out.columns:
            out[col] = ""
        out[col] = out[col].fillna("").astype(str)
    out["SearchText"] = (out["Title"].str.strip() + " " + out["Abstract"].str.strip()).str.strip()
    out["CleanText"] = out["SearchText"].map(clean_text)
    out = out.drop_duplicates(subset="PMID").reset_index(drop=True)
    return out
