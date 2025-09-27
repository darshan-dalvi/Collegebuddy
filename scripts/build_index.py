#!/usr/bin/env python3
"""
Index Builder Utility
Build or rebuild the FAISS index from documents in data/docs/
"""
import os
import sys
import logging
from pathlib import Path

# Add the src directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from dotenv import load_dotenv
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, Settings
from llama_index.vector_stores.faiss import FaissVectorStore
from llama_index.core.node_parser import SentenceSplitter
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
import faiss

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(name)s:%(message)s')
    return logging.getLogger(__name__)

def setup_llm_and_embeddings():
    """Configure Groq LLM and HuggingFace embeddings"""
    load_dotenv()
    
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable not set")
    
    model = os.environ.get("GROQ_MODEL", "llama-3.1-8b-instant")
    
    # Configure LLM
    Settings.llm = Groq(
        api_key=api_key,
        model=model,
        temperature=0.1,
    )
    
    # Configure HuggingFace embeddings
    embed_model = HuggingFaceEmbedding(
        model_name="BAAI/bge-small-en-v1.5",
        cache_folder="./cache"
    )
    Settings.embed_model = embed_model
    
    return model

def build_index():
    """Build FAISS index from documents"""
    logger = setup_logging()
    
    # Setup paths
    DATA_DIR = Path("data")
    DOCS_DIR = DATA_DIR / "docs"
    INDEX_DIR = DATA_DIR / "index"
    
    # Ensure directories exist
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    
    try:
        logger.info("🎓 CollegeBuddy Index Builder")
        logger.info("=" * 40)
        
        # Setup LLM and embeddings
        model = setup_llm_and_embeddings()
        logger.info(f"✅ Configured Groq LLM with model: {model}")
        logger.info("✅ Configured HuggingFace embeddings with model: BAAI/bge-small-en-v1.5")
        
        # Check for documents
        doc_files = list(DOCS_DIR.glob("*.txt")) + list(DOCS_DIR.glob("*.md")) + list(DOCS_DIR.glob("*.pdf"))
        if not doc_files:
            logger.error("❌ No documents found in data/docs/")
            return False
        
        logger.info(f"📚 Found {len(doc_files)} documents:")
        for doc in doc_files:
            logger.info(f"   - {doc.name}")
        
        # Load documents
        logger.info("🔄 Loading documents...")
        documents = SimpleDirectoryReader(str(DOCS_DIR)).load_data()
        logger.info(f"✅ Loaded {len(documents)} document chunks")
        
        # Create text splitter
        text_splitter = SentenceSplitter(
            chunk_size=1024,
            chunk_overlap=100
        )
        
        # Create FAISS index (384 dimensions for BAAI/bge-small-en-v1.5)
        logger.info("🔄 Creating FAISS index...")
        faiss_index = faiss.IndexFlatL2(384)
        vector_store = FaissVectorStore(faiss_index=faiss_index)
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        
        # Build vector index
        vector_index = VectorStoreIndex.from_documents(
            documents,
            storage_context=storage_context,
            transformations=[text_splitter],
        )
        
        # Persist the index
        vector_index.storage_context.persist(persist_dir=str(INDEX_DIR))
        faiss.write_index(faiss_index, str(INDEX_DIR / "index.faiss"))
        
        logger.info(f"✅ Successfully created index with {len(documents)} documents")
        logger.info(f"📁 Index saved to: {INDEX_DIR}")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Error creating index: {e}")
        return False

if __name__ == "__main__":
    success = build_index()
    if success:
        print("\n🎉 Index built successfully!")
        print("You can now start the server with: python server.py")
    else:
        print("\n❌ Failed to build index")
        sys.exit(1)