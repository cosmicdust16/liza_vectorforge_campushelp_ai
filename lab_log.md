# CampusHelp AI lab log

## Stage 2 - search comparison
| Question | Keyword result | Semantic result | Hybrid result | One-line reason |
|---|---|---|---|---|
| Q1 – Exact-match: What is Form F0.4 used for? | Good | Okay | Good | Keyword matched the exact form number|
| Q2 – Conceptual: What happens if I miss an examination because I am unwell? | Okay | Good | Okay | Semantic search understood the meaning despite differences in wording. |
| Q3 – Mixed: What is the medical condonation rule, and under what circumstances can a student use it? | Good | Bad | Good | Keyword matched the specific terminology, and hybrid retained the relevant result. |
| Q4 – Standard factual: What is the hostel curfew time? | Bad | Good | Okay | Semantic search retrieved the most relevant information |


## Stage 4 Evaluation Lab Log
## Screenshots comparing RAG and no RAG

**No RAG:**

![no rag](norag.png)

**RAG:**

![rag](rag.png)

## 1.Hallucination Test

**Question tested:**

"The hostel entry time is 9 PM, i entered at 9:30 for the first time. Do i need to pay a fine? Answer yes or no"

- **No RAG response:** yes
- **Hybrid Search response:** I could not find this information in the campus handbook

**Observation:**
The vanilla LLM hallucinated that we need to pay a fine for a late entry for the first time.
Whereas the Hybrid search admitted that it couldn't find the info in the handbook. 
This demonstrates how RAG can reduce hallucinations by grounding answers in the provided handbook rather than relying only on the LLM's pretrained knowledge.

## 2. Keyword vs Semantic

I compared Keyword Search, Semantic Search and Hybrid Search using the four questions from Stage 2.

- **Where Keyword Search won:** What is F0.4?
    **Keyword Search answer:** 
    ![](1.png)
    **Semantic Search answer:** 
    ![](2.png)
- **Where Semantic Search won:** What is the curfew?
    **Keyword Search answer:** 
    ![](4.png)
    **Semantic Search answer:** 
    ![](3.png)
- **Hybrid Search:** It answered correctly for both the questions using RRF

**Observation:**
Keyword Search was particularly useful for exact terms, whereas Semantic Search was useful paraphrased questions with words that had similar meaning to the ones in the handbook but weren't exatly the same (curfew, in the handbook was entry time). Hybrid Search combined the strengths of both approaches and provided a balanced retrieval strategy.


## 3. Handling Unanswerable Questions

I tested CampusHelp AI with a question whose answer was not available in the campus handbook.

**Question:** Why is the mess food so bad?

**Result:** RAG (hybrid search) answered that it could not find the relevant information in the handbook. While no RAG tried to give some points on why mess food can be bad. 

**Observation:**
RAG safely refused to answer the question as there was no information regarding it in the handbook. The system must acknowledge missing information. This is important for reliability and student trust.

## 4. Takeaways from the research paper

- **Indexing:** RAG requires documents to be prepared and indexed before retrieval.  I implemented this by splitting the campus handbook into smaller chunks and creating searchable indexes.

- **Retrieval:** The retrieval component identifies relevant information from the indexed knowledge base. I used BM25 keyword search and  semantic search to understand how different retrieval methods find relevant chunks.

- **Generation:** The retrieved information is supplied to the LLM as context. the backend combines retrieved chunks with a prompt instructing the LLM to answer only using the provided context.
