import os
from dotenv import load_dotenv

# LangChain components
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
# THIS IS THE MISSING IMPORT
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.tools.retriever import create_retriever_tool

# --- Define the path for the persistent vector store ---
VECTOR_STORE_PATH = "./chroma_db_local"

def build_retriever_tool():
    """
    This function builds or loads the RAG tool using a local embedding model.
    """
    # --- 1. INITIALIZE THE LOCAL EMBEDDING MODEL ---
    print("Initializing local embedding model...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    print("Local embedding model initialized.")

    # --- 2. LOAD OR CREATE THE VECTOR STORE ---
    if os.path.exists(VECTOR_STORE_PATH):
        print("Loading existing local vector store from disk...")
        vector_store = Chroma(persist_directory=VECTOR_STORE_PATH, embedding_function=embeddings)
        print("Vector store loaded successfully.")
    else:
        print("Creating new local vector store...")
        loader = TextLoader("./faq.md")
        documents = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        docs = text_splitter.split_documents(documents)
        
        vector_store = Chroma.from_documents(
            documents=docs,
            embedding=embeddings,
            persist_directory=VECTOR_STORE_PATH
        )
        print("Vector store created and saved to disk.")

    # --- 3. CREATE THE RETRIEVER TOOL ---
    retriever = vector_store.as_retriever()
    retriever_tool = create_retriever_tool(
        retriever,
        name="faq_retriever",
        description="Searches and returns information from the company's Frequently Asked Questions document. Use this for any questions about shipping, returns, exchanges, or product details."
    )
    print("Retriever tool created.")
    return retriever_tool

# This block allows you to test the tool by running this file directly
if __name__ == '__main__':
    tool = build_retriever_tool()