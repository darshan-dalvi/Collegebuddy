import os
import logging
from pathlib import Path
from typing import Dict, List, Optional
import asyncio
import uuid

from fastapi import FastAPI, File, UploadFile, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse, Response
from pydantic import BaseModel
import aiofiles
from dotenv import load_dotenv

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, Settings, load_index_from_storage
from llama_index.vector_stores.faiss import FaissVectorStore
from llama_index.core.node_parser import SentenceSplitter
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
import faiss

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use lifespan instead of deprecated on_event
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    try:
        setup_llm_and_embeddings()
        
        # Try to load existing index first
        load_or_create_index()
        
        # If no index exists or query engine is not ready, create one from existing documents
        if vector_index is None or query_engine is None:
            logger.info("No valid index found. Creating new index from existing documents...")
            success = create_index_from_docs()
            if success:
                logger.info("Successfully created index from existing documents")
            else:
                logger.warning("Failed to create index from documents")
        
        logger.info("CollegeBuddy API started successfully")
    except Exception as e:
        logger.error(f"Failed to start application: {e}")
    
    yield
    
    # Shutdown
    logger.info("CollegeBuddy API shutting down")

# Initialize FastAPI app with lifespan
app = FastAPI(
    title="CollegeBuddy API",
    description="RAG-based college enquiry chatbot",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class ChatMessage(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    answer: str
    sources: List[str] = []
    session_id: str

class IngestionStatus(BaseModel):
    status: str
    message: str
    documents_processed: int = 0

# Global variables
vector_index: Optional[VectorStoreIndex] = None
query_engine = None

# Configuration
DATA_DIR = Path("data")
DOCS_DIR = DATA_DIR / "docs"
INDEX_DIR = DATA_DIR / "index"
FRONTEND_DIR = Path(__file__).parent.parent / "frontend"  # Go up from src/ to project root, then to frontend/

# Ensure directories exist
DOCS_DIR.mkdir(parents=True, exist_ok=True)
INDEX_DIR.mkdir(parents=True, exist_ok=True)

def setup_llm_and_embeddings():
    """Configure the Groq LLM and HuggingFace embeddings"""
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
    logger.info(f"Configured Groq LLM with model: {model}")
    
    # Configure HuggingFace embeddings
    embed_model = HuggingFaceEmbedding(
        model_name="BAAI/bge-small-en-v1.5",
        cache_folder="./cache"
    )
    Settings.embed_model = embed_model
    logger.info("Configured HuggingFace embeddings with model: BAAI/bge-small-en-v1.5")

def load_or_create_index():
    """Load existing FAISS index or create a new one"""
    global vector_index, query_engine
    
    try:
        # Try to load existing index
        if (INDEX_DIR / "storage.json").exists() and (INDEX_DIR / "index.faiss").exists():
            logger.info("Loading existing FAISS index...")
            
            # Load FAISS index
            faiss_index = faiss.read_index(str(INDEX_DIR / "index.faiss"))
            vector_store = FaissVectorStore(faiss_index=faiss_index)
            storage_context = StorageContext.from_defaults(
                vector_store=vector_store,
                persist_dir=str(INDEX_DIR)
            )
            
            # Load the index from storage
            vector_index = load_index_from_storage(storage_context)
            
            # Create query engine with formatting instructions
            query_engine = vector_index.as_query_engine(
                similarity_top_k=5,
                response_mode="compact"
            )
            logger.info("Successfully loaded existing index")
            
        else:
            logger.info("No existing index found.")
            vector_index = None
            query_engine = None
            
    except Exception as e:
        logger.error(f"Error loading index: {e}")
        vector_index = None
        query_engine = None

def create_index_from_docs():
    """Create a new FAISS index from documents in the docs directory"""
    global vector_index, query_engine
    
    try:
        # Check if there are documents
        doc_files = list(DOCS_DIR.glob("*.txt")) + list(DOCS_DIR.glob("*.md")) + list(DOCS_DIR.glob("*.pdf"))
        if not doc_files:
            logger.warning("No documents found in docs directory")
            return False
        
        logger.info(f"Creating index from {len(doc_files)} documents...")
        
        # Load documents
        documents = SimpleDirectoryReader(str(DOCS_DIR)).load_data()
        if not documents:
            logger.warning("No documents could be loaded")
            return False
        
        # Create text splitter
        text_splitter = SentenceSplitter(
            chunk_size=1024,
            chunk_overlap=100
        )
        
        # Create FAISS index (using L2 distance)
        # Dimension for BAAI/bge-small-en-v1.5 is 384
        faiss_index = faiss.IndexFlatL2(384)
        vector_store = FaissVectorStore(faiss_index=faiss_index)
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        
        # Create vector index
        vector_index = VectorStoreIndex.from_documents(
            documents,
            storage_context=storage_context,
            transformations=[text_splitter],
        )
        
        # Persist the index
        vector_index.storage_context.persist(persist_dir=str(INDEX_DIR))
        
        # Save FAISS index separately
        faiss.write_index(faiss_index, str(INDEX_DIR / "index.faiss"))
        
        # Create query engine with formatting instructions
        query_engine = vector_index.as_query_engine(
            similarity_top_k=5,
            response_mode="compact"
        )
        
        logger.info(f"Successfully created index with {len(documents)} documents")
        return True
        
    except Exception as e:
        logger.error(f"Error creating index: {e}")
        return False

# Mount static files for frontend
if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")

# Serve CSS and JS files directly
@app.get("/style.css")
async def get_css():
    css_file = FRONTEND_DIR / "style.css"
    if css_file.exists():
        with open(css_file, 'r', encoding='utf-8') as f:
            content = f.read()
        return Response(content=content, media_type="text/css")
    return Response("/* CSS not found */", media_type="text/css")

@app.get("/script.js")
async def get_js():
    js_file = FRONTEND_DIR / "script.js"
    if js_file.exists():
        with open(js_file, 'r', encoding='utf-8') as f:
            content = f.read()
        return Response(content=content, media_type="application/javascript")
    return Response("// JS not found", media_type="application/javascript")

@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the main frontend page"""
    frontend_file = FRONTEND_DIR / "index.html"
    if frontend_file.exists():
        async with aiofiles.open(frontend_file, 'r', encoding='utf-8') as f:
            content = await f.read()
        return HTMLResponse(content=content)
    else:
        return HTMLResponse("""
        <html>
            <body>
                <h1>CollegeBuddy API</h1>
                <p>The API is running! Frontend not found at /frontend/index.html</p>
                <p>Available endpoints:</p>
                <ul>
                    <li><a href="/docs">API Documentation</a></li>
                    <li>POST /chat - Send chat messages</li>
                    <li>POST /upload - Upload documents</li>
                    <li>POST /rebuild-index - Rebuild the search index</li>
                    <li>GET /health - Health check</li>
                </ul>
            </body>
        </html>
        """)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "index_loaded": vector_index is not None,
        "query_engine_ready": query_engine is not None,
        "groq_configured": Settings.llm is not None
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(message: ChatMessage):
    """Handle chat messages"""
    if not query_engine:
        raise HTTPException(
            status_code=503, 
            detail="No documents indexed yet. Please upload some documents first."
        )
    
    try:
        # Generate session ID if not provided
        session_id = message.session_id or str(uuid.uuid4())
        
        # Add formatting instruction to the user's message
        formatted_message = f"""Please provide a well-structured response to this question about college information. Format your response using:
- **Bold text** for important terms, section headers, and program names
- Use numbered sections (1., 2., 3.) for step-by-step processes  
- Use bullet points (- ) for lists of items, requirements, or features
- Break information into clear paragraphs
- Use section headers with ### for major topics
- Keep the response organized and easy to scan

Question: {message.message}"""
        
        # Query the index
        response = query_engine.query(formatted_message)
        
        # Extract sources (node IDs or document names)
        sources = []
        if hasattr(response, 'source_nodes') and response.source_nodes:
            for node in response.source_nodes:
                if hasattr(node, 'metadata') and 'file_name' in node.metadata:
                    sources.append(node.metadata['file_name'])
        
        return ChatResponse(
            answer=str(response),
            sources=sources,
            session_id=session_id
        )
        
    except Exception as e:
        logger.error(f"Error processing chat message: {e}")
        raise HTTPException(status_code=500, detail="Error processing your message")

@app.post("/upload")
async def upload_files(files: List[UploadFile] = File(...)):
    """Upload documents for indexing"""
    try:
        uploaded_files = []
        
        for file in files:
            # Validate file type
            allowed_extensions = {'.txt', '.md', '.pdf'}
            file_extension = Path(file.filename).suffix.lower()
            
            if file_extension not in allowed_extensions:
                logger.warning(f"Skipping unsupported file type: {file.filename}")
                continue
            
            # Save file
            file_path = DOCS_DIR / file.filename
            async with aiofiles.open(file_path, 'wb') as f:
                content = await file.read()
                await f.write(content)
            
            uploaded_files.append(file.filename)
            logger.info(f"Uploaded: {file.filename}")
        
        if uploaded_files:
            return {
                "message": f"Successfully uploaded {len(uploaded_files)} files",
                "files": uploaded_files,
                "note": "Use /rebuild-index endpoint to update the search index"
            }
        else:
            raise HTTPException(
                status_code=400, 
                detail="No valid files were uploaded. Supported formats: .txt, .md, .pdf"
            )
            
    except Exception as e:
        logger.error(f"Error uploading files: {e}")
        raise HTTPException(status_code=500, detail="Error uploading files")

@app.post("/rebuild-index")
async def rebuild_index(background_tasks: BackgroundTasks):
    """Rebuild the FAISS index from documents in the data/docs directory"""
    def rebuild_task():
        global vector_index, query_engine
        logger.info("Starting index rebuild from data/docs directory...")
        success = create_index_from_docs()
        if success:
            logger.info("Index rebuild completed successfully")
        else:
            logger.error("Index rebuild failed")
    
    background_tasks.add_task(rebuild_task)
    
    return {
        "message": "Index rebuild started in background from data/docs directory",
        "status": "processing"
    }

@app.get("/status")
async def get_status():
    """Get the current system status"""
    doc_count = len([f for f in DOCS_DIR.glob("*") if f.is_file() and not f.name.startswith('.')])
    index_exists = (INDEX_DIR / "storage.json").exists()
    
    return {
        "documents_count": doc_count,
        "index_exists": index_exists,
        "index_loaded": vector_index is not None,
        "query_engine_ready": query_engine is not None,
        "groq_configured": Settings.llm is not None
    }

if __name__ == "__main__":
    import uvicorn
    
    # Check for required environment variables
    if not os.environ.get("GROQ_API_KEY"):
        print("⚠️  Warning: GROQ_API_KEY environment variable not set!")
        print("Set it with: $env:GROQ_API_KEY = \"your_api_key\"")
    
    print("🚀 Starting CollegeBuddy API server...")
    print("📚 Place your college documents in: data/docs/")
    print("💬 Chat interface will be available at: http://localhost:8000")
    print("📖 API docs available at: http://localhost:8000/docs")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
