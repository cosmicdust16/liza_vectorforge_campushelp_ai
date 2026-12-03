from langchain_community.document_loaders import PyPDFLoader
#one object for each page
loader = PyPDFLoader('pdffile.pdf')
docs = loader.load()
print(docs)
print(type(docs))
print(len(docs))
print(docs[0].page_content)
print(docs[0].metadata)