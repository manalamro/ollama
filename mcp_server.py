# mcp_server.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import sqlite3
import json

app = FastAPI(title="Hayallah MCP Server")

class SearchQuery(BaseModel):
    query: str
    category: Optional[str] = None
    limit: int = 10

class AddInfo(BaseModel):
    category: str
    subcategory: Optional[str] = None
    title: str
    content: str
    source: str = "User"

def get_db():
    conn = sqlite3.connect('hayallah.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/")
def root():
    return {"service": "Hayallah MCP Server", "status": "active"}

@app.post("/search")
def search(query: SearchQuery):
    """Search in Hayallah database"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Extract keywords from the query (remove common question words)
    import re
    search_text = query.query.lower().strip()
    
    # Remove punctuation and split into words
    search_text = re.sub(r'[^\w\s]', ' ', search_text)
    
    # Remove common question words and keep important keywords
    common_words = {'what', 'does', 'do', 'are', 'is', 'the', 'a', 'an', 'how', 'when', 'where', 
                    'who', 'why', 'can', 'tell', 'me', 'about', 'hayallah', 'company', 'offer', 
                    'offers', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might'}
    
    # Split into words and filter
    words = search_text.split()
    keywords = [word.strip() for word in words if word.strip() not in common_words and len(word.strip()) > 2]
    
    # Special handling: if keyword is "products", "product", "منتجات" - prioritize Products category
    product_keywords = {'products', 'product', 'منتجات', 'منتج'}
    is_product_query = any(kw.lower() in product_keywords for kw in keywords)
    
    # If we have keywords, search for each one (OR logic)
    # If no keywords (e.g., just "what does"), search for the whole query
    if keywords:
        # Build OR conditions for each keyword
        search_conditions = []
        params_list = []
        for keyword in keywords:
            search_term = f"%{keyword}%"
            search_conditions.append("(content LIKE ? OR title LIKE ?)")
            params_list.extend([search_term, search_term])
        
        where_clause = " OR ".join(search_conditions)
    else:
        # Fallback: search for the whole query
        search_term = f"%{search_text}%"
        where_clause = "(content LIKE ? OR title LIKE ?)"
        params_list = [search_term, search_term]
    
    if query.category:
        sql = f'''
            SELECT * FROM hayallah_info 
            WHERE ({where_clause}) AND category = ?
            ORDER BY 
                CASE WHEN title LIKE ? THEN 1 ELSE 2 END,
                CASE WHEN category = 'Products' THEN 1 ELSE 2 END
            LIMIT ?
        '''
        params_list.append(query.category)
        # Add ordering params (use first keyword for title priority)
        if keywords:
            params_list.append(f"%{keywords[0]}%")
        else:
            params_list.append(f"%{search_text}%")
        params_list.append(query.limit)
    else:
        # If it's a product query, return all Products (no content search needed)
        if is_product_query:
            sql = '''
                SELECT * FROM hayallah_info 
                WHERE category = 'Products'
                ORDER BY title
                LIMIT ?
            '''
            params_list = [query.limit]
        else:
            # Prioritize Products category and titles that match keywords
            sql = f'''
                SELECT * FROM hayallah_info 
                WHERE {where_clause}
                ORDER BY 
                    CASE WHEN category = 'Products' THEN 1 ELSE 2 END,
                    CASE WHEN title LIKE ? THEN 1 ELSE 2 END
                LIMIT ?
            '''
            # Add ordering params (use first keyword for title priority)
            if keywords:
                params_list.append(f"%{keywords[0]}%")
            else:
                params_list.append(f"%{search_text}%")
            params_list.append(query.limit)
    
    cursor.execute(sql, params_list)
    results = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return {
        "query": query.query,
        "count": len(results),
        "results": results
    }

@app.get("/categories")
def get_categories():
    """Get all available categories"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT category FROM hayallah_info")
    categories = [row[0] for row in cursor.fetchall()]
    conn.close()
    return {"categories": categories}

@app.post("/add")
def add_info(info: AddInfo):
    """Add new information to database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO hayallah_info (category, subcategory, title, content, source)
        VALUES (?, ?, ?, ?, ?)
    ''', (info.category, info.subcategory, info.title, info.content, info.source))
    
    info_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return {
        "status": "success",
        "message": "Information added successfully",
        "id": info_id
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)