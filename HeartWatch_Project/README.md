# HeartWatch
**Text Mining and Information Retrieval for Cardiac Monitoring Research**

HeartWatch organizes and explores PubMed publications about ECG monitoring, arrhythmia detection, heart rate variability, and wearable/remote cardiac monitoring. It combines text preprocessing, TF-IDF retrieval, cosine similarity, and exploratory NMF topic modeling. It is a research-literature discovery tool, **not** a clinical decision, diagnostic, or treatment system.

## Project contents

- `data/heartwatch_articles.csv` — fixed corpus of 397 unique PubMed records.
- `data/heartwatch_articles_test.csv` — 15-record test sample supplied with the project.
- `data/heartwatch_preprocessed.csv` — preprocessed corpus snapshot (397 records).
- `notebooks/01_data_collection.ipynb` through `05_evaluation_visualization.ipynb` — collection, preprocessing, retrieval, topic modeling, and evaluation workflow.
- `src/` — reusable preprocessing, search, and topic-modeling modules.
- `app/app.py` — Streamlit user interface.
- `evaluation/` — sample queries, review worksheet generator, and evaluation script.
- `tests/` — automated smoke/unit tests.
- `docs/` — project documentation and progress report.

## Setup

Python 3.10+ is recommended. From this directory:

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the application

```bash
streamlit run app/app.py
```

Use **Search publications** to enter a natural-language keyword query, filter by category and year, and inspect ranked publications. Use **Explore topics** to fit an NMF model, inspect top terms, and view the number of articles assigned to each topic. The About tab describes the corpus and scope.

## Run the notebooks

Start Jupyter from the project root:

```bash
jupyter notebook
```

Run notebooks 01–05 in order. Notebook 01 contacts NCBI PubMed and may return a different corpus on a later run. The included CSV is the fixed snapshot used for reproducible downstream experiments; start at Notebook 02 if you do not want to recollect data. The collection notebook's `EMAIL` value should be replaced with a valid contact email before rerunning it.

## Evaluation

The project includes 50 binary relevance judgments (five queries × ten ranked results) in `evaluation/relevance_judgments.csv`. Re-run the evaluation with:

```bash
python evaluation/evaluate.py
```

Current macro results: Precision@5 = 0.720 and Precision@10 = 0.680. Per-query results are saved to evaluation/precision_metrics.csv. The judgments represent this specific query set and are not a guarantee of performance on all searches. The relevance judgments used for evaluation are stored in evaluation/relevance_judgments.csv. To reproduce the evaluation results, run:
python evaluation/evaluate.py

## Tests

```bash
python -m pytest -q
```

## Methods

1. **Preprocessing:** lowercase normalization, token extraction, punctuation/digit removal, stop-word removal, and combined title/abstract text. Records with missing abstracts are retained when their titles are usable.
2. **Retrieval:** TF-IDF with unigram/bigram features and cosine-similarity ranking. Similarity scores are not probabilities.
3. **Topic modeling:** NMF over TF-IDF features. Topics are exploratory patterns, not validated clinical classes; inspect representative publications before naming them.
4. **Evaluation:** manually judged relevance labels and macro Precision@5/Precision@10.

## Data and limitations

The supplied snapshot has 397 unique PMIDs, 369 records with abstracts, and 28 without abstracts. Publication years range from 1978 to 2026 in this snapshot. PubMed indexing and search results change over time; the collection notebook retrieves up to 100 records per query category, and categories may overlap. Missing abstracts, query design, corpus size, vocabulary choices, and subjective relevance judgments can affect results.

## Citation and source

The corpus was collected from PubMed using NCBI Entrez E-utilities. Cite the NCBI E-utilities documentation and relevant scikit-learn documentation for TF-IDF, cosine similarity, and NMF in the final report.
# HeartWatch_Project
# HeartWatch_Project
# HeartWatch_Project
