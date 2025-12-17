from services.confluence_client import fetch_confluence_pages
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import Chroma
 
CHROMA_DIR = "chroma_db"
 
def index_confluence_space():
    pages = fetch_confluence_pages()
 
    texts = [p["content"] for p in pages]
 
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )
 
    docs = splitter.create_documents(texts)
 
    embeddings = OpenAIEmbeddings()
 
    Chroma.from_documents(
        docs,
        embeddings,
        persist_directory=CHROMA_DIR
    )
 
def retrieve_context(query: str) -> str:
    embeddings = OpenAIEmbeddings()
    db = Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings
    )
 
    results = db.similarity_search(query, k=4)
    return "\n\n".join(r.page_content for r in results)