# web_app.py
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from starlette.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional
import os
import requests
from hayallah_agent_simple import ask_hayallah  # We'll use the simple version

app = FastAPI(title="Hayallah AI Assistant")

# Create templates directory if it doesn't exist
os.makedirs("templates", exist_ok=True)

# Initialize templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/ask")
async def ask_question(request: Request):
    """API endpoint to ask questions"""
    try:
        data = await request.json()
        question = data.get("question", "").strip()
        
        if not question:
            return JSONResponse(
                {"error": "Please provide a question"},
                status_code=400
            )
        
        print(f"📥 Question received: {question}")
        
        # Get answer from our agent (this may take time with Ollama)
        try:
            answer = ask_hayallah(question)
        except Exception as agent_error:
            print(f"❌ Agent error: {agent_error}")
            return JSONResponse(
                {"error": f"Error generating response: {str(agent_error)}. Please make sure Ollama is running."},
                status_code=500
            )
        
        return {
            "question": question,
            "answer": answer,
            "status": "success"
        }
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return JSONResponse(
            {"error": str(e)},
            status_code=500
        )

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    # Check if MCP server is running
    mcp_status = "unknown"
    try:
        response = requests.get("http://localhost:8000/", timeout=2)
        mcp_status = "connected" if response.status_code == 200 else "error"
    except:
        mcp_status = "disconnected"
    
    return {
        "status": "healthy",
        "service": "Hayallah AI Assistant",
        "ollama": "http://localhost:11434",
        "mcp_server": {
            "url": "http://localhost:8000",
            "status": mcp_status
        }
    }

# Data management endpoints
class AddInfoRequest(BaseModel):
    category: str
    subcategory: Optional[str] = None
    title: str
    content: str
    source: str = "Web Interface"

@app.post("/api/add-info")
async def add_info(request: AddInfoRequest):
    """Add new information to database via MCP server"""
    try:
        response = requests.post(
            "http://localhost:8000/add",
            json={
                "category": request.category,
                "subcategory": request.subcategory,
                "title": request.title,
                "content": request.content,
                "source": request.source
            },
            timeout=5
        )
        
        if response.status_code == 200:
            return JSONResponse({
                "status": "success",
                "message": "Information added successfully",
                "data": response.json()
            })
        else:
            raise HTTPException(status_code=500, detail="Failed to add information to database")
    
    except requests.exceptions.ConnectionError:
        raise HTTPException(status_code=503, detail="MCP server is not available. Please start it with: python3 mcp_server.py")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.get("/api/categories")
async def get_categories():
    """Get all available categories from database"""
    try:
        response = requests.get("http://localhost:8000/categories", timeout=5)
        if response.status_code == 200:
            return response.json()
        else:
            raise HTTPException(status_code=500, detail="Failed to fetch categories")
    except requests.exceptions.ConnectionError:
        raise HTTPException(status_code=503, detail="MCP server is not available")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    
    print("🚀 Starting Hayallah AI Assistant Web App...")
    print("🔗 Access at: http://localhost:8080")
    print("📊 Health check: http://localhost:8080/api/health")
    print("\nMake sure these services are running:")
    print("1. Ollama: ollama serve")
    print("2. MCP Server: python3 mcp_server.py")
    
    uvicorn.run(app, host="0.0.0.0", port=8080)