"""Exploratory NMF topic modeling over TF-IDF article text."""
import pandas as pd
from sklearn.decomposition import NMF
from sklearn.feature_extraction.text import TfidfVectorizer
from .preprocessing import prepare_articles

def fit_topics(articles, n_topics=5, n_top_words=10, random_state=42):
    prepared = prepare_articles(articles)
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", max_features=12000,
                                 min_df=2, sublinear_tf=True)
    matrix = vectorizer.fit_transform(prepared["SearchText"].fillna(""))
    if matrix.shape[1] == 0:
        raise ValueError("No usable terms found for topic modeling.")
    n_topics = max(1, min(int(n_topics), matrix.shape[0], matrix.shape[1]))
    model = NMF(n_components=n_topics, init="nndsvda", random_state=random_state,
                max_iter=500, l1_ratio=0.0)
    doc_topic = model.fit_transform(matrix)
    terms = vectorizer.get_feature_names_out()
    topic_rows = []
    for idx, weights in enumerate(model.components_):
        top_indices = weights.argsort()[::-1][:n_top_words]
        topic_rows.append({"Topic": idx + 1, "Keywords": ", ".join(terms[top_indices]),
                           "TopTerms": terms[top_indices].tolist()})
    prepared["DominantTopic"] = doc_topic.argmax(axis=1) + 1
    prepared["TopicStrength"] = doc_topic.max(axis=1)
    return prepared, topic_rows, model, vectorizer, doc_topic
