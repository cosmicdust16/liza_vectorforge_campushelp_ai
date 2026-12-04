from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from sentence_transformers import SentenceTransformer #embedding model
import chromadb
from rank_bm25 import BM25Okapi 
import numpy as np

#STAGE 1
#----------------------------------------------------------

#first, load the campus handbook
#loader object
loader = PyPDFLoader('campus_handbook.pdf')
doc = loader.load() #doesn't need lazy_load as it's only 9 pages
# print(len(doc)) #contains 9 document objects, one for each page
# print(doc[3])#page 4

#splitting it into chunks
#splitter object
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 500,
    chunk_overlap = 50
)
chunks = splitter.split_documents(doc)
# for chunk in chunks:
#     print(chunk.page_content)
#     print('\n')
print('The total number of chunks are: ',len(chunks))

#extract text from chunks
#list comprehension 
chunk_texts = [chunk.page_content for chunk in chunks]
#unique ids for each chunk
chunk_id = [f"chunk{i}" for i in range(len(chunk_texts))] #we need unique id for when the chatbot provides sources


#load the hugging face model 
embedding_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

#test the embedding model. The dimension of the embedding is 384
test_embedding = embedding_model.encode("What is the curfew?")
# print(test_embedding)
# print(len(test_embedding)) #384

#generate embeddings for the chunks
embeddings = embedding_model.encode(chunk_texts).tolist() #returns numpy array so we convert into ordinary list


#create chromadb client
client = chromadb.PersistentClient(path = 'chroma_db') #path tells where to store the database
#persistent - database remains even after python program is closed
#create one collection
collection = client.get_or_create_collection(
    name = 'campus_handbook',
    metadata = {"hnsw:space": "cosine"} #uses cosine distance
)

#adding to chromadb
#check if old entries are there. delete them
old = collection.get()['ids']
if old:
    collection.delete(ids = old)

#add
collection.add(
    ids = chunk_id,
    documents= chunk_texts,
    embeddings=embeddings
)


#BM25
tokenized_chunks = [text.lower().split() for text in chunk_texts]
#lower - we don't want capitalization to categorise the same word differently.
#split - splits the text by whitespaces

#build BM25 index
bm25 = BM25Okapi(tokenized_chunks)
#BM25Okapi takes the tokenized documents and builds an index that can calculate relevance scores for search queries.

print("Total chunks in chromadb: ", collection.count())
print('Total chunks in BM25: ', len(tokenized_chunks))


#STAGE 2
#---------------------------------------------------------
#keyword searching
def keyword_search(query, k=3):
    #tokenize query
    tokenized_query = query.lower().split()
    scores = bm25.get_scores(tokenized_query) #calc bm25 score for each chunk
    indices = np.argsort(scores)[::-1][:k] 
    #argsort - returns indices after sorting, rather than the objects itself. we use indices as they connect it to the id
    #  [::-1] - descending order
    #[:k] - first 3
    results = []
    for i in indices:
        results.append({
            "id":chunk_id[i],
            "text":chunk_texts[i],
            "score":float(scores[i]) #float makes it easier to work with json later
        })
    return results

#semantic searching
def semantic_search(query, k=3):
    query_embedding = embedding_model.encode(query).tolist()

    search_results = collection.query( #performs the similarity search
        query_embeddings = [query_embedding],
        n_results=k
    )
    results = []
    for i in range(len(search_results["ids"][0])):
        results.append({
            "id": search_results["ids"][0][i],
            "text": search_results["documents"][0][i],
            "score": float(search_results["distances"][0][i])
        })
        #[0] as we only have one query
        #query returns multiple things in the json object, like - ids, documents, distances
    return results

#hybrid search
def hybrid_search(query, k=3):
    k_results = keyword_search(query)
    s_results = semantic_search(query)
    rrf_scores = {} #id+score
    for rank, result in enumerate(k_results, start=1):
        rrf_scores[result["id"]] =( rrf_scores.get(result["id"], 0) + 1 / (60 + rank))
    for rank, result in enumerate(s_results, start=1):
            rrf_scores[result["id"]] =( rrf_scores.get(result["id"], 0) + 1 / (60 + rank))
    ranked_chunks = sorted(
        rrf_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )
    results = []

    for id, score in ranked_chunks[:k]:
        idx = chunk_id.index(id)
        results.append({
            "id": id,
            "text": chunk_texts[idx],
            "score": score
        })

    return results
        

#testing
# Testing: runs only when retriever.py is executed directly
if __name__ == "__main__":
    query = "Which courses are available at NITK?"

    print("\nkeyword")
    for result in keyword_search(query):
        print(result)

    print("\nsemantic")
    for result in semantic_search(query):
        print(result)

    print("\nhybrid")
    for result in hybrid_search(query):
        print(result)
            

