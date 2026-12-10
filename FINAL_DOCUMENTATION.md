# HeartWatch — Final Software Documentation

## 1. Project Overview

### 1.1 Purpose

HeartWatch is a text mining and information retrieval app designed to help users explore research publications related to cardiac monitoring. This project focuses on scientific literature involving topics such as electrocardiogram (ECG) monitoring, arrhythmia detection, heart rate variability (HRV), wearable devices, and remote cardiac monitoring.

Searching through huge collections of academic publications can be extremely time consuming. HeartWatch addresses this problem by providing a searchable interface that allows users to retrieve relevant publications, apply filters, inspect article information, and explore more general themes within the research collection.

The application combines natural language processing (NLP), information retrieval, and topic modeling techniques to make the research literature simple to navigate.

### 1.2 Intended Users

HeartWatch is intended for:
- Students/researchers or even doctors studying cardiac monitoring technologies.
- People exploring academic literature related to ECG monitoring and arrhythmia detection.
- Researchers interested in wearable and remote cardiac monitoring.
- Users who want to identify relevant publications and explore themes across a collection of scientific articles.

### 1.3 Scope and Intended Use

HeartWatch is a research exploration and information retrieval tool. It is designed to help users discover and organize scientific publications, not to interpret patient data or provide medical recommendations.

**HeartWatch is not a medical device and must not be used for diagnosis, treatment decisions, or clinical recommendations.** Search results and topic modeling outputs are intended to support literature exploration only.

---

## 2. System Requirements and Installation

### 2.1 Requirements

The application requires:

- Python 3.10 or later
- pip
- Git
- A modern web browser
- An internet connection for initial dependency installation and any live PubMed data collection performed through the notebooks

The project uses Python libraries for data processing, natural language processing, information retrieval, topic modeling, visualization, testing, and the Streamlit interface.

The complete dependency list is provided in `requirements.txt`.

### 2.2 Download the Project

Clone the public GitHub repository:

```bash
git clone https://github.com/elizabethbinkina/HeartWatch.git
cd HeartWatch
```

Alternatively, download the repository as a ZIP file from GitHub and extract it locally.

### 2.3 Create a Virtual Environment

Creating a virtual environment is recommended to isolate the project's dependencies.

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2.4 Install Dependencies

Install the required packages:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Once installation is complete, the application is ready to run.

---

## 3. Project Structure

The project is organized into separate directories for the application, source code, datasets, notebooks, evaluation, testing, and documentation.

```text
HeartWatch/
│
├── app/
│   └── app.py
│
├── data/
│   ├── heartwatch_articles.csv
│   ├── heartwatch_articles_test.csv
│   └── heartwatch_preprocessed.csv
│
├── docs/
│   └── final_documentation.md
│
├── evaluation/
│   └── evaluate.py
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_text_preprocessing.ipynb
│   ├── 03_information_retrieval.ipynb
│   ├── 04_topic_modeling.ipynb
│   └── 05_evaluation_visualization.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── search_engine.py
│   └── topic_modeling.py
│
├── tests/
│
├── .gitignore
├── README.md
└── requirements.txt
```

### Directory Descriptions

| Directory/File | Purpose |
|---|---|
| `app/` | Contains the Streamlit application and user interface. |
| `data/` | Contains the collected publication dataset, test sample, and preprocessed data. |
| `docs/` | Contains project documentation. |
| `evaluation/` | Contains scripts used to evaluate information retrieval performance. |
| `notebooks/` | Contains the step-by-step development and analysis workflow. |
| `src/` | Contains reusable modules for preprocessing, search, and topic modeling. |
| `tests/` | Contains automated tests for core functionality. |
| `requirements.txt` | Lists the Python dependencies required to run the project. |

---

## 4. Dataset and Data Collection

### 4.1 Data Source

The HeartWatch dataset consists of academic publications retrieved from PubMed using the National Center for Biotechnology Information (NCBI) E-utilities API.

PubMed was selected because it provides access to scientific literature in biomedical and health-related research.

The data collection process focuses on four research categories related to cardiac monitoring:

1. Electrocardiogram (ECG) monitoring
2. Arrhythmia detection
3. Heart rate variability (HRV)
4. Wearable and remote cardiac monitoring

The collection process uses category-specific search queries and retrieves up to 100 records per category.

### 4.2 Collection Process

The data collection workflow is implemented in `01_data_collection.ipynb`.

The process consists of the following steps:

1. Submit search queries to PubMed using NCBI E-utilities.
2. Retrieve publication identifiers through the ESearch endpoint.
3. Fetch publication metadata using the EFetch endpoint.
4. Parse the returned XML records.
5. Extract relevant publication information.
6. Combine records from the different research categories.
7. Remove duplicate publications using PubMed identifiers.
8. Save the resulting dataset as a CSV file.

### 4.3 Dataset Fields

The collected dataset contains the following publication information:

| Field | Description |
|---|---|
| `PMID` | Unique PubMed identifier for the publication. |
| `Title` | Title of the research publication. |
| `Authors` | Authors associated with the publication. |
| `Year` | Year the publication was published. |
| `Journal` | Journal in which the publication appeared. |
| `Abstract` | Abstract describing the research. |
| `Category` | Research category associated with the collection query. |

### 4.4 Missing Data

Some PubMed records do not contain abstracts. These publications are retained in the dataset rather than removed.

When an abstract is unavailable, the publication title is still used to represent the document during text processing and retrieval.

This approach preserves relevant publications while allowing the search engine to work with the available textual information.

### 4.5 Dataset Files

- `heartwatch_articles.csv`: Collected publication dataset.
- `heartwatch_articles_test.csv`: Smaller test dataset containing a sample of records.
- `heartwatch_preprocessed.csv`: Dataset containing the processed text used by the application.

The application uses the collected dataset as its research corpus. The saved CSV files allow the application to run without repeating the original PubMed collection process.

---

## 5. Text Preprocessing

### 5.1 Overview

Text preprocessing is performed before documents are indexed for information retrieval.

The objective is to standardize the publication text and reduce unnecessary variation so that the search engine can compare documents more effectively.

The preprocessing workflow is implemented in `02_text_preprocessing.ipynb` and the reusable module `src/preprocessing.py`.

### 5.2 Preprocessing Steps

The preprocessing workflow includes:

1. **Text combination:** Publication titles and abstracts are combined to create a document representation.
2. **Lowercasing:** All text is converted to lowercase to avoid treating capitalization differences as separate terms.
3. **Tokenization:** Text is separated into individual tokens.
4. **Punctuation removal:** Punctuation is removed from the processed text.
5. **Digit removal:** Numeric characters are removed from the cleaned text.
6. **Stop-word removal:** Common words that contribute limited information to retrieval are removed.

Records without abstracts are retained, with their titles providing the textual content.

The project does not apply stemming or lemmatization.

### 5.3 Output

The resulting processed documents are stored in `heartwatch_preprocessed.csv`.

This processed dataset is used by the information retrieval and topic modeling components.

---

## 6. Information Retrieval and Search

### 6.1 Overview

HeartWatch uses a TF-IDF-based information retrieval system to identify publications relevant to a user's natural language query.

The search engine is implemented in `src/search_engine.py` and demonstrated in `03_information_retrieval.ipynb`.

### 6.2 TF-IDF Vectorization

Term Frequency-Inverse Document Frequency (TF-IDF) represents each publication as a numerical vector based on the terms it contains.

TF-IDF considers:
- **Term frequency:** How frequently a term appears in a document.
- **Inverse document frequency:** How informative a term is across the document collection.

Terms that are common across many documents receive less weight, while more distinctive terms can receive greater weight.

HeartWatch uses unigram and bigram features to represent individual words and two-word phrases.

The TF-IDF representation allows the system to compare the user's query against the publication collection.

### 6.3 Cosine Similarity

Cosine similarity is used to measure the similarity between the query vector and each publication vector.

The search engine calculates similarity scores and ranks publications from most similar to least similar.

The highest-ranking publications are returned to the user.

**Important:** Similarity scores represent relative textual similarity. They are not probabilities, measures of clinical relevance, or guarantees that a publication answers the user's question.

### 6.4 Search Functionality

Users can:
- Enter a natural language search query.
- Retrieve publications ranked by similarity.
- Filter results by research category.
- Filter publications by year.
- Inspect publication details.
- Explore relevant research without manually reviewing the entire dataset.

---

## 7. Topic Modeling

### 7.1 Overview

In addition to individual publication retrieval, HeartWatch includes topic modeling to help users explore broader research themes.

Topic modeling is implemented in `src/topic_modeling.py` and demonstrated in `04_topic_modeling.ipynb`.

### 7.2 Non-Negative Matrix Factorization

HeartWatch uses Non-Negative Matrix Factorization (NMF) to identify groups of terms that frequently occur together across the publication collection.

NMF decomposes the document-term matrix into two lower-dimensional matrices:

- A document-topic matrix representing the association between publications and topics.
- A topic-term matrix representing the association between topics and terms.

The resulting topics provide a way to explore patterns across the research literature.

### 7.3 Topic Exploration

Users can select the number of topics and generate a topic model through the application.

The topic modeling output includes:
- Identified topics.
- Important terms associated with each topic.
- Publication associations that help illustrate the themes.

The project uses five topics in its primary notebook analysis.

Topic labels and interpretations are exploratory. The terms associated with a topic should be reviewed by a human rather than treated as definitive scientific categories.

---

## 8. Application User Guide

### 8.1 Launching HeartWatch

From the project root directory, activate the virtual environment and run:

```bash
streamlit run app/app.py
```

Streamlit will start a local web server and display a URL in the terminal. Open the provided URL in a web browser to access the application.

### 8.2 Searching for Publications

1. Open the HeartWatch application.
2. Locate the search interface.
3. Enter a natural language query related to cardiac monitoring.
4. Submit the query.
5. Review the ranked publication results.

For example, a user can search:

`Wearable ECG monitoring for atrial fibrillation`

The application returns publications ranked according to their textual similarity to the query.

### 8.3 Filtering Results

Users can narrow the returned publications using the available filters.

**Category filter:** Select a research category to focus on a particular area of cardiac monitoring.

**Year filter:** Restrict results to a selected publication year or year range, depending on the available interface controls.

Filters help users explore a more focused subset of the research collection.

### 8.4 Reviewing Publication Details

Users can inspect individual search results to view available publication information, including:

- Publication title
- Authors
- Publication year
- Journal
- Abstract, when available
- Research category

This allows users to evaluate the returned publications and decide which ones are relevant to their research interests.

### 8.5 Exploring Topics

The topic modeling functionality allows users to explore broader themes across the publication collection.

1. Navigate to the topic modeling section of the application.
2. Select the desired number of topics.
3. Generate the topics.
4. Review the terms associated with each topic.
5. Explore the publications associated with the identified themes.

Topic modeling is intended to complement search functionality by helping users understand patterns across the research collection.

### 8.6 About Section

The About section provides information about HeartWatch, its purpose, and its intended use.

It also clarifies that the application is designed for research exploration and is not intended for clinical or diagnostic purposes.

---

## 9. Evaluation

### 9.1 Evaluation Objective

The information retrieval system was evaluated to assess whether the publications returned by HeartWatch were relevant to the user's search query.

The evaluation was performed in `05_evaluation_visualization.ipynb`, with reusable evaluation functionality in `evaluation/evaluate.py`.

### 9.2 Evaluation Methodology

A manual relevance assessment was conducted using five representative search queries.

For each query, the top 10 retrieved publications were reviewed and assigned a binary relevance judgment:

- `1`: Relevant to the search query.
- `0`: Not relevant to the search query.

This produced 50 manually reviewed query-result pairs.

The evaluation focuses on Precision at K (P@K), which measures the proportion of the top K retrieved publications that were judged relevant.

### 9.3 Evaluation Metrics

**Precision at 5 (P@5)**

The proportion of the top five retrieved publications that are relevant.

\[
P@5 = \frac{\text{Relevant publications in top 5}}{5}
\]

**Precision at 10 (P@10)**

The proportion of the top ten retrieved publications that are relevant.

\[
P@10 = \frac{\text{Relevant publications in top 10}}{10}
\]

### 9.4 Evaluation Results

The manually reviewed queries and their precision scores are shown below.

| Search Query | P@5 | P@10 |
|---|---:|---:|
| Electrocardiogram monitoring | 0.80 | 0.80 |
| Heart rate variability and sleep | 0.80 | 0.60 |
| Machine learning arrhythmia detection | 0.80 | 0.90 |
| Remote cardiac monitoring devices | 0.80 | 0.80 |
| Wearable ECG monitoring for atrial fibrillation | 0.40 | 0.30 |
| **Macro Average** | **0.720** | **0.680** |

### 9.5 Interpretation

The system achieved a macro-average Precision at 5 of 0.720 and Precision at 10 of 0.680 across the five evaluated queries.

These results indicate that the system generally retrieves relevant publications near the top of the ranked results for the selected queries.

Performance varied across search topics. For example, the query involving wearable ECG monitoring for atrial fibrillation had lower precision than the other evaluated queries.

This suggests that retrieval performance can depend on the specificity of the query and the terminology used in the publication collection.

The evaluation is based on a relatively small, manually judged sample. The results should therefore be interpreted as an initial assessment rather than a comprehensive benchmark of retrieval performance.

---

## 10. Testing

### 10.1 Automated Testing

The project includes automated tests for important preprocessing, retrieval, and topic modeling functionality.

Run the test suite from the project root:

```bash
python -m pytest -q
```

The documented test suite contains five tests.

### 10.2 Test Coverage

The tests cover the following areas:

| Test Area | Description |
|---|---|
| Text normalization | Verifies that text preprocessing produces the expected cleaned text. |
| Title-only records | Checks that publications without abstracts can still be processed. |
| Search ranking | Verifies that relevant documents can be retrieved and ranked. |
| Category filtering | Checks that search results can be restricted by publication category. |
| Out-of-vocabulary queries | Verifies that queries without matching vocabulary return empty results appropriately. |
| NMF dimensions | Checks that topic modeling produces the expected matrix dimensions. |

### 10.3 Application Testing

The Streamlit interface was also tested for its primary user-facing functionality:

- Search submission and result display.
- Category and year filtering.
- Publication detail inspection.
- Topic exploration.

Screenshots were retained during interface testing.

Automated tests and interface testing serve different purposes: automated tests verify individual components, while application testing checks that users can interact with the integrated system.

---

## 11. Limitations and Future Improvements

### 11.1 Current Limitations

**Dataset coverage:** The application relies on a defined collection of PubMed publications. It does not represent all available cardiac monitoring research.

**Abstract availability:** Some publications do not include abstracts. These records are retained using their titles as the available text.

**Search methodology:** TF-IDF and cosine similarity rely on textual overlap. The system may not fully capture semantic relationships, synonyms, or the intended meaning of complex queries.

**Evaluation size:** The retrieval evaluation uses five queries and 50 manually judged results. A larger evaluation set would provide a more comprehensive assessment.

**Topic interpretation:** NMF topics are exploratory and require human interpretation. The model does not automatically establish definitive research categories.

**Clinical limitations:** HeartWatch does not analyze patient records, ECG signals, or other clinical measurements. It is a literature exploration tool only.

### 11.2 Potential Future Improvements

Potential extensions include:

- Expanding the PubMed dataset with additional research categories and search queries.
- Incorporating more advanced semantic retrieval methods, such as transformer-based embeddings.
- Improving query handling through synonym expansion and medical terminology support.
- Expanding the manually labeled evaluation dataset.
- Comparing TF-IDF retrieval against alternative information retrieval approaches.
- Adding additional topic modeling methods and topic visualization.
- Supporting periodic dataset updates.

---

## 12. Reproducibility and Execution

The project separates data collection, preprocessing, information retrieval, topic modeling, and evaluation into individual notebooks and reusable Python modules.

The notebooks document the development workflow, while the `src/` directory contains reusable functionality used by the application.

The following commands can be used to reproduce the main project workflows.

### Run the Application

```bash
streamlit run app/app.py
```

### Run the Evaluation Script

```bash
python evaluation/evaluate.py
```

### Run Automated Tests

```bash
python -m pytest -q
```

### Explore the Development Notebooks

```bash
jupyter notebook
```

Open the notebooks in numerical order to review the data collection, preprocessing, retrieval, topic modeling, and evaluation workflows.

The saved datasets allow users to run the application without repeating the initial data collection process.

---

## 13. References

1. National Center for Biotechnology Information (NCBI). *Entrez Programming Utilities (E-utilities).* https://www.ncbi.nlm.nih.gov/books/NBK25501/

2. Pedregosa, F., et al. (2011). *Scikit-learn: Machine Learning in Python.* Journal of Machine Learning Research, 12, 2825–2830. https://jmlr.org/papers/v12/pedregosa11a.html

3. Scikit-learn Documentation. *TfidfVectorizer.* https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html

4. Scikit-learn Documentation. *Non-negative Matrix Factorization.* https://scikit-learn.org/stable/modules/decomposition.html#nmf

5. Streamlit Documentation. *Streamlit API Reference.* https://docs.streamlit.io/

---

## 14. Project Summary

HeartWatch provides an integrated application for searching and exploring academic publications related to cardiac monitoring.

The project combines PubMed data collection, text preprocessing, TF-IDF information retrieval, cosine similarity ranking, and NMF topic modeling within an interactive Streamlit interface.

The evaluation demonstrates the system's ability to retrieve relevant publications across several representative research queries, while the modular project structure supports reproducibility, testing, and future development.

By bringing together search and topic exploration, HeartWatch offers a practical way to navigate a focused collection of scientific literature.

## 15. Statement on AI Use

AI tools (Cluad, copilot, chatgpt) were used throughout the development of HeartWatch to support documentation, development of front end, and debugging. Specifically, AI assistance was used for:

- **Documentation and Writing:** Improving clarity, grammar, organization, formatting, and overall readability of the project documentation.
- **Frontend Development:** Assisting with code generation and implementation of components of the Streamlit user interface.
- **Debugging and Troubleshooting:** Identifying errors, understanding error messages, suggesting potential solutions, and resolving implementation issues.

AI-generated suggestions and code were reviewed, tested, and incorporated as appropriate throughout the development process.