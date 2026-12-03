from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader('pdffile.pdf')
doc = loader.load()
vector_store = Chroma(
    embedding_function= OpenAIEmbeddings(),
    persist_directory= 'chromadb',
    collection_name= 'sample'
)
vector_store.add_documents(doc)
vector_store.get(
    include=[]
)
vector_store.similarity_search(
    query = 'query',
    k=2
)
vector_store.update_document(
    # document_id=doc_id,
    # document= updated_doc
)
vector_store.delete(ids = [])