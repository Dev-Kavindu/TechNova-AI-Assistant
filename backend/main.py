import os
import re
from dotenv import load_dotenv

# Load environment variables at application startup (BEFORE any engine imports)
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'), override=True)

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from engine import answer_question
import uvicorn
from typing import List, Optional

# උඩින් තියෙන imports ටික එහෙමම තියෙන්න දෙන්න

# මෙතන බලන්න - root_path එක එකතු කළා
app = FastAPI(
    title="My AI Assignment API",
    root_path="/api", 
    docs_url="/docs",
    openapi_url="/openapi.json"
)

# Configure CORS for development and production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def parse_response_and_sources(response_text: str) -> tuple[str, List[str]]:
    """
    Parse the AI response to extract sources and clean the text.
    
    Handles patterns like:
    - (source: filename)
    - (source: file1, file2)
    - References: filename
    - References: file1, file2
    
    Returns:
        tuple: (cleaned_response_text, list_of_sources)
    """
    sources = []
    cleaned_text = response_text
    
    # Pattern 1: (source: ...) - handles single or multiple files
    source_pattern = r'\(source:\s*([^)]+)\)'
    source_matches = re.findall(source_pattern, response_text, re.IGNORECASE)
    
    if source_matches:
        for match in source_matches:
            # Split by comma if multiple files
            files = [f.strip() for f in match.split(',')]
            sources.extend(files)
    
    # Pattern 2: References: ... - handles single or multiple files at line/end
    references_pattern = r'References:\s*([^\n]+?)(?:\n|$)'
    references_matches = re.findall(references_pattern, response_text, re.IGNORECASE)
    
    if references_matches:
        for match in references_matches:
            # Split by comma if multiple files
            files = [f.strip() for f in match.split(',')]
            sources.extend(files)
    
    # Remove the source citations from the text
    cleaned_text = re.sub(source_pattern, '', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(references_pattern, '', cleaned_text, flags=re.IGNORECASE)
    
    # Clean up extra whitespace
    cleaned_text = cleaned_text.strip()
    
    # Filter out "none" responses and duplicates
    sources = [s for s in sources if s.lower() != 'none']
    sources = list(dict.fromkeys(sources))  # Remove duplicates while preserving order
    
    return cleaned_text, sources

class HistoryEntry(BaseModel):
    role: str  # 'user' or 'assistant'
    content: str

class ChatRequest(BaseModel):
    question: str
    category: str = "All"
    history: Optional[List[HistoryEntry]] = None

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    # Convert history entries to dict format for engine
    history = []
    if request.history:
        for entry in request.history:
            history.append({
                "role": entry.role,
                "content": entry.content
            })
    
    response = answer_question(request.question, request.category, history)
    
    # Parse response to extract sources and clean text
    cleaned_response, sources = parse_response_and_sources(response)
    
    return JSONResponse(content={
        "response": cleaned_response,
        "sources": sources
    })

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
