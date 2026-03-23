from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

# read pdf file
pdf_path=Path(__file__).parent / "nodejs.pdf"

# pdf to docs splitting pdf to pages
loader=PyPDFLoader(file_path=pdf_path)
docs=loader.load()

# pages to chunks splitting page to chunk is a paragraph with some previous text for reference
text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=400)
chunks=text_splitter.split_documents(documents=docs)

# vector embadding
embadding_model=OpenAIEmbeddings(
    model="text-embedding-3-large"
)

# storage data to vector DB
vector_store=QdrantVectorStore.from_documents(
    documents=chunks,
    embadding=embadding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

