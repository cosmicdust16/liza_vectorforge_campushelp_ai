from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
loader = DirectoryLoader(
    path = 'docs',
    glob = '*.pdf', #'**/*' - all files, any type
    loader_cls= PyPDFLoader
)
docs = loader.load()
print(len(docs))
print(docs[3].page_content)
print(docs[3].metadata)