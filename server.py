"""
CollegeBuddy - RAG-based College Enquiry Chatbot
Main server entry point
"""
import uvicorn
import os
from pathlib import Path

def main():
    """Main entry point for the CollegeBuddy server"""
    # Check for required environment variables
    if not os.environ.get("GROQ_API_KEY"):
        print("⚠️  Warning: GROQ_API_KEY environment variable not set!")
        print("Please create a .env file with your Groq API key or set the environment variable:")
        print("$env:GROQ_API_KEY = \"your_api_key_here\"")
        print("\nThe system will still start but chat functionality may not work.")
    
    print("🚀 Starting CollegeBuddy API server...")
    print("📚 Documents are loaded from: data/docs/")
    print("💬 Chat interface: http://localhost:8000")
    print("📖 API documentation: http://localhost:8000/docs")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    
    try:
        uvicorn.run(
            "src.main:app",
            host="127.0.0.1",
            port=8000,
            reload=False,  # Disable reload to prevent crashes
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"❌ Server failed to start: {e}")

if __name__ == "__main__":
    main()