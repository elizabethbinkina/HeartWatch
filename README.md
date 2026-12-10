# HeartWatch
**Text Mining and Information Retrieval for Cardiac Monitoring Research**

HeartWatch is a research-literature discovery application that organizes and explores PubMed publications related to ECG monitoring, arrhythmia detection, heart rate variability, and wearable or remote cardiac monitoring.

The application combines text preprocessing, TF-IDF information retrieval, cosine similarity ranking, and exploratory Non-negative Matrix Factorization (NMF) topic modeling to help users discover relevant cardiac-monitoring research.

**HeartWatch is a research tool, not a clinical decision-support, diagnostic, or treatment system.**

## Project Features

- **PubMed Data Collection:** Retrieves research publications across four cardiac-monitoring categories using NCBI Entrez E-utilities.
- **Text Preprocessing:** Cleans and normalizes publication titles and abstracts while retaining records with missing abstracts when titles are available.
- **Information Retrieval:** Uses TF-IDF vectorization and cosine similarity to rank publications based on user queries.
- **Topic Modeling:** Applies NMF to identify recurring themes across the research corpus.
- **Interactive Application:** Provides a Streamlit interface for searching publications, filtering results, and exploring topics.
- **Evaluation:** Measures retrieval performance using manually assigned relevance judgments and Precision@5 and Precision@10.

## Repository Structure

- `data/` — Fixed PubMed corpus, test sample, and preprocessed dataset.
- `notebooks/` — Five notebooks covering data collection, preprocessing, information retrieval, topic modeling, and evaluation.
- `src/` — Reusable preprocessing, search-engine, and topic-modeling modules.
- `app/` — Streamlit application.
- `evaluation/` — Sample queries, relevance judgments, and evaluation scripts.
- `tests/` — Automated tests.
- `docs/` — Final software documentation and project documentation.

## Installation

Python 3.10 or newer is recommended.

Clone the repository and navigate to the project directory:

```bash
git clone https://github.com/elizabethbinkina/HeartWatch.git
cd HeartWatch
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Application

Launch the Streamlit application from the project root:

```bash
streamlit run app/app.py
```

Open the local URL displayed in the terminal.

### Using HeartWatch

**Search Publications**
- Enter a natural-language research query.
- Filter publications by research category and publication year.
- Select the number of results to display.
- Expand individual publications to review their authors, journal, abstract, PMID, and similarity score.

**Explore Topics**
- Select the number of topics.
- Generate an NMF topic model.
- Examine the highest-weight terms and publication distributions across topics.

**About**
- Review the research scope, corpus information, and methodology.

## Evaluation Results

The retrieval system was evaluated using five sample queries and ten ranked results per query, producing 50 manually judged query-result pairs.

| Metric | Macro-average |
|---|---:|
| Precision@5 | 0.720 |
| Precision@10 | 0.680 |

Relevance judgments were assigned manually by reviewing publication titles and abstracts. These results represent the selected queries and judgment set, not a guarantee of performance across all searches.

To reproduce the evaluation:

```bash
python evaluation/evaluate.py
```

## Running Tests

Run the automated test suite:

```bash
python -m pytest -q
```

## Running the Notebooks

To explore the full research workflow:

```bash
jupyter notebook
```

Run notebooks 01–05 in sequence.

Notebook 01 retrieves data from PubMed and may produce different results when rerun. The supplied CSV corpus is the fixed snapshot used for the reported downstream experiments. To reproduce the current experiments without recollecting data, begin with Notebook 02.

## Documentation

See the complete [Final Software Documentation](docs/FINAL_SOFTWARE_DOCUMENTATION.md) for:

- Detailed installation and usage instructions.
- Dataset description and collection methodology.
- Text preprocessing and information retrieval implementation.
- NMF topic modeling methodology.
- Evaluation methodology and results.
- Testing and known limitations.

## Data and Limitations

The supplied PubMed corpus is a research snapshot. Search results and indexing can change over time. Missing abstracts, query design, corpus size, vocabulary settings, and subjective relevance judgments may affect retrieval performance.

NMF topics are exploratory patterns that require human interpretation.

## References

- [NCBI Entrez Programming Utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501/)
- [scikit-learn TF-IDF Vectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)
- [scikit-learn Cosine Similarity](https://scikit-learn.org/stable/modules/metrics.html#cosine-similarity)
- [scikit-learn Non-negative Matrix Factorization](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.NMF.html)
- [Streamlit Documentation](https://docs.streamlit.io/)