# IR-Assignment-1

## Description

This Assignment is an Information Retrieval (IR) system built from scratch for Trump speech corpus search. It demonstrates basic IR pipeline components:

- corpus loading from `speeches/`
- text preprocessing (tokenization, lowercasing, stopword removal, Porter stemming)
- inverted index construction (`inverted_index.py`)
- positional index construction (`positional_index.py`)
- boolean query evaluation (`boolean_query.py`)
- proximity query evaluation (`proximity_query.py`)
- Tkinter GUI for interactive search (`gui.py`)

The system uses 56 speech documents (named `speech_0.txt` through `speech_55.txt`) and a stopword list (`stopwords/stopwords.txt`).

## Setup

1. Clone or open the repo in your workspace:

```bash
cd /path/to/IR-Assignment-1
```

2. Create and activate a virtual environment (recommended):

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Optional dependency details:

- `nltk` (Porter stemmer)
- `tkinter` (standard Python GUI, usually included)

5. (Optional) Build indexes. If you are sharing a ZIP package with pre-built indexes, skip this step.

```bash
python src\inverted_index.py
python src\positional_index.py
```

- `inverted_index.py` writes `src/inverted_index.json`
- `positional_index.py` writes `src/positional_index.json`

## Usage

### CLI

- Boolean queries:

```bash
python src\boolean_query.py
```

Supported query patterns:
- single term
- implicit AND (`term1 term2`)
- explicit `AND` / `OR`
- `NOT term`
- parenthesized expressions `term1 AND ( term2 OR term3 )`

- Proximity queries:

```bash
python src\proximity_query.py
```

Enter `term1 term2 /k` to find documents where both terms appear within `k` words.

### GUI

Launch interactive application:

```bash
python src\gui.py
```

Features:

- Boolean search tab with result counts and matched doc IDs
- Proximity search tab requiring term1, term2, and window k
- Built-in sample query chips

## Indexing and preprocessing

`src/preprocessing.py` does:
- load speech documents order by numeric filename
- lowercase and apostrophe normalization
- regex word tokenization (`\b[a-z]+\b`)
- stopwords removal from provided list
- Porter stemming
- preserve token positions for positional index

`src/inverted_index.py` and `src/positional_index.py` both call `preprocess()` to generate indices.

## Data files

- `speeches/speech_<n>.txt` (documents)
- `stopwords/stopwords.txt`
- `src/inverted_index.json`, `src/positional_index.json` (generated)
