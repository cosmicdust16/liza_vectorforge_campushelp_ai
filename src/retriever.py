from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from sentence_transformers import SentenceTransformer #embedding model
import chromadb
from rank_bm25 import BM25Okapi 

#STAGE 1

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