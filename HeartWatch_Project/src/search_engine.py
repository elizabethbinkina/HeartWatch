"""TF-IDF and cosine-similarity retrieval for HeartWatch."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .preprocessing import prepare_articles

class HeartWatchSearch:
    def __init__(self, articles, max_features=12000):
        self.articles = prepare_articles(articles)
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=max_features,
                                          stop_words="english", sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform(self.articles["SearchText"].fillna(""))

    def search(self, query, top_k=10, category="All categories", year_from=None, year_to=None):
        query = "" if query is None else str(query).strip()
        columns = list(self.articles.columns) + ["RelevanceScore"]
        if not query or not self.vectorizer.vocabulary_:
            return pd.DataFrame(columns=columns)
        q_vec = self.vectorizer.transform([query])
        if q_vec.nnz == 0:
            return pd.DataFrame(columns=columns)
        scores = cosine_similarity(q_vec, self.matrix).ravel()
        results = self.articles.copy()
        results["RelevanceScore"] = scores
        if category and category != "All categories":
            results = results[results["Category"].fillna("").str.contains(category, regex=False)]
        years = pd.to_numeric(results["Year"], errors="coerce")
        if year_from is not None:
            results = results[years >= int(year_from)]
        if year_to is not None:
            years = pd.to_numeric(results["Year"], errors="coerce")
            results = results[years <= int(year_to)]
        results = results[results["RelevanceScore"] > 0]
        return results.sort_values(["RelevanceScore", "Year"], ascending=[False, False]).head(max(1, int(top_k))).reset_index(drop=True)
