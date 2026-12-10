from pathlib import Path
import sys
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.search_engine import HeartWatchSearch
from src.topic_modeling import fit_topics

st.set_page_config(page_title="HeartWatch", page_icon="❤️", layout="wide")
st.title("❤️ HeartWatch")
st.caption("Explore scientific literature on cardiac monitoring and cardiovascular health")
data_path = ROOT / "data" / "heartwatch_articles.csv"

@st.cache_data
def load_data(path):
    return pd.read_csv(path)

@st.cache_resource
def build_search(data):
    return HeartWatchSearch(data)

if not data_path.exists():
    st.error(f"Dataset not found: {data_path}")
    st.stop()
articles = load_data(str(data_path))
searcher = build_search(articles)

search_tab, topics_tab, about_tab = st.tabs(["🔎 Search publications", "🧠 Explore topics", "ℹ️ About"])
with search_tab:
    query = st.text_input("Search cardiac monitoring research", placeholder="e.g., wearable ECG for atrial fibrillation")
    c1, c2, c3 = st.columns(3)
    categories = ["All categories"] + sorted({c.strip() for value in articles["Category"].fillna("") for c in str(value).split(";") if c.strip()})
    category = c1.selectbox("Research category", categories)
    years = pd.to_numeric(articles["Year"], errors="coerce").dropna()
    min_year = int(years.min()) if not years.empty else 1900
    max_year = int(years.max()) if not years.empty else 2100
    year_from = c2.number_input("From year", min_value=min_year, max_value=max_year, value=min_year)
    year_to = c3.number_input("To year", min_value=min_year, max_value=max_year, value=max_year)
    top_k = st.slider("Number of results", 5, 25, 10)
    if query.strip():
        results = searcher.search(query, top_k=top_k, category=category, year_from=year_from, year_to=year_to)
        st.write(f"Found **{len(results)}** matching publications (ranked by TF-IDF cosine similarity).")
        if results.empty:
            st.info("No results. Try a broader query or different terms.")
        for _, row in results.iterrows():
            with st.expander(f"{row['Title']}  ·  {row['Year']}  ·  Score {row['RelevanceScore']:.3f}"):
                st.write(f"**Authors:** {row['Authors'] or 'Not available'}")
                st.write(f"**Journal:** {row['Journal'] or 'Not available'}")
                st.write(f"**Category:** {row['Category'] or 'Not categorized'}")
                st.write(row['Abstract'] or "Abstract unavailable.")
                st.caption(f"PubMed PMID: {row['PMID']}")
    else:
        st.info("Enter a search query to retrieve ranked publications.")
with topics_tab:
    st.write("NMF identifies recurring word patterns across article titles and abstracts. Topics require human interpretation and are not clinical classifications.")
    n_topics = st.slider("Number of topics", 2, 10, 5)
    if st.button("Generate topics"):
        with st.spinner("Fitting NMF topic model..."):
            prepared, topic_rows, model, vectorizer, doc_topic = fit_topics(articles, n_topics=n_topics)
        for row in topic_rows:
            st.markdown(f"**Topic {row['Topic']}** — {row['Keywords']}")
        st.subheader("Articles by dominant topic")
        counts = prepared["DominantTopic"].value_counts().sort_index()
        st.bar_chart(counts)
        st.caption("Topic labels are inferred from the highest-weight terms; inspect representative articles before assigning clinical meaning.")
with about_tab:
    st.markdown("""**Project:** HeartWatch — Text Mining and Information Retrieval for Cardiac Monitoring Research  
**Data source:** PubMed records collected for this course project.  
**Methods:** text preprocessing, TF-IDF, cosine similarity, and NMF topic modeling.  
**Scope:** research-literature discovery only; not intended for diagnosis or treatment.""")
    st.metric("Publications in source dataset", len(articles))
    st.metric("Publications with abstracts", int(articles["Abstract"].fillna("").str.strip().ne("").sum()))
