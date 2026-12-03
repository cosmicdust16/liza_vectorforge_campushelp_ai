from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter, Language
from langchain_community.document_loaders import PyPDFLoader
from langchain_experimental.text_splitter import SemanticChunker 
loader = PyPDFLoader('pdffile.pdf')
docs = loader.load()

text = """Imagine a student asks a chatbot: "What is the hostel curfew time at my college?" A
normal AI model (like ChatGPT) has never read your college's rulebook, so it will either say
"I don't know" or, worse, make up an answer that sounds correct. This is called
hallucination.
In this project you will build CampusHelp AI: a small web app that answers student
questions only from an official College Academic and Hostel Rulebook. This rulebook is a
local document that public AI models have never seen"""

textCode = """charsplitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 15,
    separator=' '
)

recSplitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 25
)

# resultTxt = charsplitter.split_text(text)
# resultPdf = charsplitter.split_documents(docs)
resultTxt = recSplitter.split_text(text)
resultPdf = recSplitter.split_documents(docs)

print(len(resultPdf))
for result in resultPdf:
    print(result.page_content)
    print('\n')
"""

charsplitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 15,
    separator=' '
)

recSplitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 25
)

codeSplitter = RecursiveCharacterTextSplitter.from_language(
    language = Language.PYTHON,
    chunk_size = 150,
    chunk_overlap = 10
)
# resultTxt = charsplitter.split_text(text)
# resultPdf = charsplitter.split_documents(docs)
resultTxt = recSplitter.split_text(text)
resultPdf = recSplitter.split_documents(docs)
resultCode = codeSplitter.split_text(textCode)
print(len(resultCode))
#print(resultCode)
for result in resultCode:
    print(result)
    print('\n')

