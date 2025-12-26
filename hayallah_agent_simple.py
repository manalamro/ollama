# hayallah_agent_simple.py
from langchain_ollama import ChatOllama
import requests
import os

# Option to use Ollama or return direct database results
USE_OLLAMA = os.getenv('USE_OLLAMA', 'false').lower() == 'true'  # Default: false (fast mode)

if USE_OLLAMA:
    # Keep model loaded in memory (important for speed!)
    os.environ['OLLAMA_KEEP_ALIVE'] = '-1'
    
    # Initialize Ollama with optimized settings for speed
    llm = ChatOllama(
        model="llama2",
        base_url="http://localhost:11434",
        temperature=0.1,
        timeout=60.0,  # Reduced timeout
        num_predict=100,
    )
else:
    llm = None  # We'll use direct database results

def query_database(query: str) -> str:
    """Query Hayallah database through MCP server"""
    try:
        response = requests.post(
            "http://localhost:8000/search",
            json={"query": query, "limit": 5},  # 5 results to get more specific ones
            timeout=5  # 5 seconds timeout for database query
        )
        
        if response.status_code == 200:
            data = response.json()
            if data["results"]:
                formatted_results = []
                for item in data["results"]:
                    formatted_results.append(
                        f"Title: {item.get('title', 'N/A')}\n"
                        f"Category: {item.get('category', 'N/A')}\n"
                        f"Content: {item.get('content', 'N/A')}\n"
                        f"Source: {item.get('source', 'N/A')}\n"
                    )
                return "\n---\n".join(formatted_results)
            return "No relevant information found in database."
        return "Error connecting to database."
    
    except Exception as e:
        return f"Database query failed: {str(e)}"

def ask_hayallah(question: str):
    """Simple function to ask questions about Hayallah"""
    print(f"🔍 Query: {question}")
    
    # Get data from database
    context = query_database(question)
    
    # FAST MODE: Return database results directly (no Ollama)
    if not USE_OLLAMA:
        if context == "No relevant information found in database." or "Error connecting" in context or "Database query failed" in context:
            return "I don't have specific information about this topic in the database. Please ask about Hayallah products, history, values, services, production, or nutrition."
        else:
            # Format the database results nicely
            blocks = context.split('\n---\n')
            answer_parts = []
            
            # Filter to show Products category first, then others
            products_blocks = [b for b in blocks if 'Category: Products' in b]
            other_blocks = [b for b in blocks if 'Category: Products' not in b]
            sorted_blocks = products_blocks + other_blocks
            
            for block in sorted_blocks[:3]:  # Max 3 results, Products first
                lines = block.split('\n')
                title = None
                content = None
                
                # Parse lines more carefully
                current_content_lines = []
                for line in lines:
                    line = line.strip()
                    if line.startswith('Title:'):
                        title = line.replace('Title:', '').strip()
                    elif line.startswith('Content:'):
                        # Start collecting content
                        content_text = line.replace('Content:', '').strip()
                        if content_text:
                            current_content_lines = [content_text]
                    elif line.startswith('Category:') or line.startswith('Source:'):
                        # Skip these lines
                        continue
                    elif current_content_lines and line:
                        # Continue collecting content if we've started
                        current_content_lines.append(line)
                
                # Join content lines
                if current_content_lines:
                    content = ' '.join(current_content_lines).strip()
                
                if title and content:
                    answer_parts.append(f"**{title}**: {content}")
            
            if answer_parts:
                return "\n\n".join(answer_parts)
            else:
                # Fallback: return formatted context (remove labels but keep info)
                formatted = context.replace('Title:', '').replace('Category:', '').replace('Source:', '').replace('\n---\n', '\n\n').strip()
                return formatted[:800] if len(formatted) > 800 else formatted
    
    # SLOW MODE: Use Ollama (if enabled)
    try:
        if context == "No relevant information found in database.":
            prompt = f"Q: {question}\nA: I don't have that info. Ask about Hayallah products, history, or services."
        else:
            # Extract only Title and Content (most important)
            lines = context.split('\n')
            key_info = []
            current_content = ""
            for line in lines:
                if 'Title:' in line:
                    if current_content:
                        key_info.append(current_content[:150])
                        current_content = ""
                    key_info.append(line.replace('Title:', '').strip()[:50])
                elif 'Content:' in line:
                    current_content = line.replace('Content:', '').strip()
                elif current_content and len(current_content) < 150:
                    current_content += " " + line.strip()
            
            if current_content:
                key_info.append(current_content[:150])
            
            # Ultra-short prompt (max 300 chars total)
            info_text = ' | '.join(key_info[:3])[:250]
            prompt = f"Info: {info_text}\nQ: {question}\nA:"
        
        # Get response from Ollama with timeout
        response = llm.invoke(prompt)
        return response.content
        
    except Exception as e:
        print(f"⚠️ Ollama error: {e}, falling back to direct results")
        # Fallback to direct database results
        if context != "No relevant information found in database.":
            lines = context.split('\n')
            content_lines = [l.replace('Content:', '').strip() for l in lines if 'Content:' in l]
            return content_lines[0] if content_lines else context[:300]
        return "Sorry, I couldn't process your question. Please try again."

if __name__ == "__main__":
    # Test
    question = "What products does Hayallah offer?"
    answer = ask_hayallah(question)
    print(f"\nQuestion: {question}")
    print(f"Answer: {answer}")