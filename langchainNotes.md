<h1> RAG</h1>

- document loaders
- text splitters
- vector databases
- retrievers

<h2>Document loaders </h2>
components in langchain used to load data from various sources into a standardized format (usually as doc objects) which can then be used for chunking, embedding, retrieval and generation\
each document object has page_content and metadata (source etc)

- TextLoader
- PyPDFLoader - works page wise, creates one document object per page
- WebBaseLoader - to load and extract text content from web pages(URLs). works well with static pages (text). uses BeautifulSoup
- CSVLoader - to load CSV files. Allocates one document object per entry in the CSV file.
- DirectoryLoader - loads multiple files in a directory

lazy_load() - loads on demand, unlike normal load(). returns a generator of document objects. docs are not all loaded at once, they're fetched as needed.


<h2> Text Splitting </h2>
Process of breaking large chunks of text into smaller chunks that an LLM can manage effectively.

- length based text splitting - fixed char/token length. splitter object has chunk size, chunk overlap and separator
- recursive character text splitting - (higher preference splitting)paragraphs->lines->words->characters(low). It's the most used
- document structure based - extension of recursive character text splitter. For special type of documents like codes, markdown files. Uses different separators like class, def, etc.
- semantic meaning based - still experimental. Compares line by line semantic store to split
