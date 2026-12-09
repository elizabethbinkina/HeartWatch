# HeartWatch — Final Software Documentation

## 1. Project overview

HeartWatch is an Information retrieval and text-mining application for exploring PubMed literature about ECG monitoring, arrhythmia detection, heart rate variability, and wearable or remote cardiac monitoring. Intended users are students and researchers surveying literature. It is not a medical device and must not be used for diagnosis or treatment.

## 2. Installation and requirements

Use Python 3.10 or newer (preferably newer). Install dependencies with `pip install -r requirements.txt` from the project root. Launch the user interface with `streamlit run app/app.py`; launch notebooks with `jupyter notebook` from the project root. See README for virtual-environment commands.

## 3. Data

The fixed input file is `data/heartwatch_articles.csv`. It contains 397 unique publications and 7 fields: PMID, Title, Authors, Year, Journal, Abstract, and Category. The collection notebook searches PubMed in 4 topical categories and requests up to 100 records per category. Results can overlap across categories; duplicate PMIDs are removed and category memberships are retained. The snapshot contains 369 abstracts and 28 missing abstracts. Records with a title but no abstract are retained. The included `heartwatch_articles_test.csv` is a separate 15-record sample. PubMed results change over time, so the supplied CSV is the fixed corpus for reproducing the current downstream workflow.

## 4. How to use the software

1. Install the requirements and launch Streamlit.
2. In **Search publications**, enter a query such as `wearable ECG monitoring for atrial fibrillation`.
3. Narrow results by research category and publication-year range, and choose the number of results.
4. Expand a result to inspect authors, journal, category, abstract, PMID, and similarity score.
5. In **Explore topics**, choose a topic count and select **Generate topics**. Review the top terms and dominant-topic chart. Topic names require human interpretation.
6. In **About**, review the data source, methods, scope, and corpus counts.

## 5. Implementation

`src/preprocessing.py` validates required fields, fills absent metadata with empty strings, combines title and abstract, normalizes text, removes punctuation/digits and stop words, and retains records with titles even if abstracts are absent. `src/search_engine.py` builds a TF-IDF matrix using unigrams and bigrams and ranks query matches using cosine similarity. Category and year filters are applied to the ranked result set. `src/topic_modeling.py` fits non-negative matrix factorization to TF-IDF features, assigns each publication its strongest topic, and returns top-weighted terms. `app/app.py` exposes search, topic exploration, and About tabs through Streamlit.

## 6. Evaluation

The retrieval system was evaluated using five sample queries and the top ten retrieved articles for each query (50 query-result pairs). Each pair has a binary relevance judgment (`1` = relevant; `0` = not relevant) in `evaluation/relevance_judgments.csv`. The evaluation script computes Precision@5 and Precision@10 per query and macro-averages across the five queries.

| Query | Precision@5 | Precision@10 |
|---|---:|---:|
| electrocardiogram monitoring | 0.80 | 0.80 |
| heart rate variability and sleep | 0.80 | 0.60 |
| machine learning arrhythmia detection | 0.80 | 0.90 |
| remote cardiac monitoring devices | 0.80 | 0.80 |
| wearable ECG monitoring for atrial fibrillation | 0.40 | 0.30 |
| **Macro-average** | **0.720** | **0.680** |

These are results for the supplied set of five queries and the recorded relevance judgments; they should not be interpreted as universal performance guarantees. The lowest-performing query was `wearable ECG monitoring for atrial fibrillation`, suggesting that this query/topic deserves further review. The complete per-query output is saved in `evaluation/precision_metrics.csv` and can be reproduced with `python evaluation/evaluate.py`.

## 7. Testing

Automated tests were run from the assembled project root with `python -m pytest -q`: **5 passed**. Tests cover text normalization, retention of title-only records, search ranking, category filtering, empty results for out-of-vocabulary queries, and NMF output dimensions. The Streamlit interface was also launched locally and exercised for publication search, category/year filtering, expanded article details, and topic exploration. Final demonstration screenshots are retained with the submission materials.


## 8. Individual contribution

Elizabeth Binkina (Net ID: binkina2), hours spent: somewhere between ~56 hrs - 65 hrs (didnt keep track)

## 9. References

- National Center for Biotechnology Information (NCBI), Entrez Programming Utilities (E-utilities) documentation: https://www.ncbi.nlm.nih.gov/books/NBK25501/
- scikit-learn, `TfidfVectorizer`: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- scikit-learn, cosine similarity: https://scikit-learn.org/stable/modules/metrics.html#cosine-similarity
- scikit-learn, Non-negative Matrix Factorization: https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.NMF.html
- Streamlit documentation: https://docs.streamlit.io/
