<H1> VECTORFORGE LEARNING PHASE - CAMPUS HELP AI<H1>

# CampusHelp AI — Retrieval-Augmented Generation (RAG)

## Google drive link for the demo-
 
https://drive.google.com/file/d/1boSuOuz2OuAe0lcgSlgYbSc_gC2HIhJZ/view?usp=sharing

##  Project Overview

CampusHelp AI is a document-based question-answering application developed as part of Project Vectorforge. It uses Retrieval-Augmented Generation (RAG) to answer student questions using information from an academic and hostel handbook.

Unlike a conventional chatbot that relies only on its pretrained knowledge, CampusHelp AI retrieves relevant passages from a local knowledge base and supplies them to a Large Language Model (LLM) before generating an answer.

The application supports four modes:

- **No RAG (Vanilla LLM):** Sends the question directly to the LLM without retrieving handbook content.
- **Keyword Search:** Uses BM25 to find passages containing relevant keywords.
- **Semantic Search:** Uses embeddings to find passages based on meaning rather than exact wording.
- **Hybrid Search:** Combines keyword and semantic retrieval using Reciprocal Rank Fusion (RRF).
---

##  Project Architecture

The project follows three main RAG stages: Indexing, Retrieval, and Generation, with a Streamlit frontend providing the user interface.

### Stage 1: Indexing

The handbook is loaded and divided into smaller text segments called chunks.

The assignment recommends an initial chunk size of approximately 500 characters with an overlap of 50 characters. Chunking makes the document easier to search while overlap helps preserve context between neighbouring chunks.

Each chunk receives a unique identifier, such as `chunk_0` or `chunk_1`, allowing retrieved passages to be traced and displayed.

The same chunks are used for both keyword and semantic indexing to ensure a fair comparison between retrieval methods.

### Stage 2: Retrieval

The application implements three retrieval strategies.

**A. Keyword Search — BM25**

BM25, implemented using `rank_bm25`, ranks passages according to the occurrence and relevance of query terms.

**B. Semantic Search — ChromaDB and Embeddings**

Semantic search converts text into numerical vectors called embeddings. The assignment specifies `sentence-transformers/all-MiniLM-L6-v2` as the embedding model, with ChromaDB used to store and search the vectors.


**C. Hybrid Search — Reciprocal Rank Fusion**

Hybrid search combines the BM25 and semantic search rankings using Reciprocal Rank Fusion.
The scoring formula used in the assignment is:

`RRF(d) = 1/(60 + keyword_rank) + 1/(60 + semantic_rank)`

### Stage 3: Generation

The backend uses a Ollama to connect to an language model(gemini4:12b).
For retrieval-based modes, the model receives the student's question along with the sources retrieved by backend.py

In No RAG mode, retrieval is skipped and the question is sent directly to the model. This provides a baseline for evaluating the effect of RAG.

### Stage 4: Frontend

The frontend is developed using Streamlit. It allows the user to choose one of the four modes(none, keyword, semantic, hybrid).

It also has a section which displays the retrieved sources along with their chunk ids.

The frontend communicates with the FastAPI backend through a POST request to `http://localhost:8000/ask`.
---


## Project Deliverables

The final submission includes:

1. `retriever.py` — document chunking, indexing and retrieval.
2. `backend.py` — FastAPI backend and LLM integration.
3. `app.py` — Streamlit frontend.
4. `requirements.txt` — project dependencies.
5. Two screenshots: no RAG vs RAG along with the retrieved chunks
6. `lab_log.md` — evaluation results and three takeaways from Section II of Gao et al.

---
