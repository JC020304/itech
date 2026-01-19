import os
from typing import List
from app.core.config import settings

# Mock/Import Logic for Dev Environment without heavy deps
try:
    from langchain_community.document_loaders import PyPDFLoader, TextLoader
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_community.vectorstores import Chroma
    
    # Initialize Embeddings (Local for now)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Initialize Vector Store
    vector_db_path = settings.VECTOR_DB_DIR
    os.makedirs(vector_db_path, exist_ok=True)
    
    vector_store = Chroma(
        persist_directory=vector_db_path,
        embedding_function=embeddings,
        collection_name="contracts"
    )
    HAS_DEPS = True
except ImportError:
    HAS_DEPS = False
    print("Warning: Vector DB dependencies not found. Using Mock.")

def add_contract_to_vector_db(user_id: str, file_path: str, contract_name: str):
    """
    Process PDF, chunk it, and add to Vector DB with user_id metadata
    """
    if not HAS_DEPS:
        return True

    # 1. Load PDF
    if file_path.lower().endswith(".pdf"):
        loader = PyPDFLoader(file_path)
        documents = loader.load()
    elif file_path.lower().endswith(".txt"):
        loader = TextLoader(file_path)
        documents = loader.load()
    else:
        return False
        
    # 2. Split Text
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = text_splitter.split_documents(documents)
    
    # 3. Add Metadata (CRITICAL for Isolation)
    for chunk in chunks:
        chunk.metadata["user_id"] = user_id
        chunk.metadata["contract_name"] = contract_name
        
    # 4. Add to Chroma
    vector_store.add_documents(chunks)
    return True

def search_relevant_contexts(user_id: str, query: str, k: int = 5) -> List[str]:
    """
    Search vector DB for chunks relevant to query, restricted to user_id
    """
    if not HAS_DEPS:
        return [f"Mock Context for user {user_id} regarding {query}"]

    # Filter by user_id is MANDATORY for isolation
    results = vector_store.similarity_search(
        query,
        k=k,
        filter={"user_id": user_id}
    )
    
    return [doc.page_content for doc in results]
