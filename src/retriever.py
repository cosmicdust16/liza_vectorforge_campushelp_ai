from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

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
