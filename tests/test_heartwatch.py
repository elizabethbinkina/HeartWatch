from pathlib import Path
import sys
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.preprocessing import prepare_articles, clean_text
from src.search_engine import HeartWatchSearch
from src.topic_modeling import fit_topics

def sample():
    return pd.DataFrame([
        {"PMID":"1", "Title":"Wearable ECG monitoring", "Abstract":"A wearable ECG detects atrial fibrillation.", "Year":"2024", "Category":"ECG Monitoring", "Authors":"", "Journal":""},
        {"PMID":"2", "Title":"Heart rate variability during sleep", "Abstract":"Heart rate variability and sleep quality.", "Year":"2022", "Category":"Heart Rate Variability", "Authors":"", "Journal":""},
        {"PMID":"3", "Title":"Remote cardiac monitoring", "Abstract":"Wearable devices monitor cardiac rhythm.", "Year":"2021", "Category":"Wearable Cardiac Monitoring", "Authors":"", "Journal":""},
        {"PMID":"4", "Title":"Arrhythmia detection with machine learning", "Abstract":"ECG classification model.", "Year":"2023", "Category":"Arrhythmia Detection", "Authors":"", "Journal":""},
    ])

def test_clean_text():
    assert clean_text("ECG Monitoring, 2024!") == "ecg monitoring"

def test_prepare_articles_keeps_title_without_abstract():
    d = sample(); d.loc[0, "Abstract"] = None
    p = prepare_articles(d)
    assert len(p) == 4 and p.loc[0, "CleanText"] == "wearable ecg monitoring"

def test_search_rank_and_filters():
    engine = HeartWatchSearch(sample())
    result = engine.search("wearable ECG", top_k=3)
    assert not result.empty and result.iloc[0].PMID == "1"
    filtered = engine.search("wearable ECG", category="ECG Monitoring")
    assert set(filtered.Category) == {"ECG Monitoring"}

def test_unknown_query_returns_empty():
    assert HeartWatchSearch(sample()).search("xyzzyqv").empty

def test_topic_modeling_outputs_assignments():
    prepared, topics, model, vectorizer, scores = fit_topics(sample(), n_topics=2, random_state=42)
    assert len(topics) == 2 and len(prepared) == 4 and scores.shape == (4, 2)
