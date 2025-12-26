# hayallah_agent.py
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END
from langchain_core.tools import Tool
from typing import TypedDict, Annotated, List
from langchain_core.messages import HumanMessage, AIMessage
import requests
import json

# 1. Initialize Ollama
llm = ChatOllama(
    model="llama2",  # or "mistral", "qwen", etc.
    base_url="http://localhost:11434",
    temperature=0.3
)

# 2. Define State
class AgentState(TypedDict):
    question: str
    database_results: List[dict]
    context: str
    final_answer: str
    messages: Annotated[list, "messages"]

# 3. Database Tool via MCP
def query_database(query: str) -> str:
    """Query Hayallah database through MCP server"""
    try:
        response = requests.post(
            "http://localhost:8000/search",
            json={"query": query, "limit": 5}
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

# Create tool
db_tool = Tool(
    name="HayallahDatabase",
    func=query_database,
    description="Search Hayallah company database for information about products, history, values, etc."
)

# 4. Define Graph Nodes
def search_database(state: AgentState):
    """Search database for relevant information"""
    print(f"🔍 Searching database for: {state['question']}")
    
    # Use the tool to query database
    db_results = db_tool.invoke(state['question'])
    
    return {
        "database_results": [db_results],
        "context": db_results
    }

def generate_response(state: AgentState):
    """Generate final answer using Ollama"""
    print("🤖 Generating response with Ollama...")
    
    # Prepare prompt with context
    context_text = state.get('context', 'No information found in database.')
    
    if context_text == "No relevant information found in database.":
        # If no database info, still try to answer generically
        prompt = f"""
        You are a helpful assistant for Hayallah Company, a dairy products company in Saudi Arabia.
        
        User Question: {state['question']}
        
        Instructions:
        1. Answer politely that you don't have specific information about this topic in the database
        2. Offer to help with other questions about Hayallah products, services, or company information
        3. Be friendly and professional
        
        Answer:
        """
    else:
        # Use database context
        prompt = f"""
        You are a helpful assistant for Hayallah Company, a leading dairy products company in Saudi Arabia.
        
        Context from database:
        {context_text}
        
        User Question: {state['question']}
        
        Instructions:
        1. Answer based primarily on the database context provided above
        2. If the database contains relevant information, use it to provide a comprehensive answer
        3. Be accurate, helpful, and professional
        4. If relevant, mention specific details from the context (products, dates, locations, etc.)
        5. If the question asks about something not in the database context, acknowledge that and provide general information if appropriate
        
        Answer in Arabic if the question is in Arabic, otherwise answer in English:
        """
    
    # Call Ollama
    response = llm.invoke(prompt)
    
    return {
        "final_answer": response.content,
        "messages": state.get("messages", []) + [
            HumanMessage(content=state['question']),
            AIMessage(content=response.content)
        ]
    }

# 5. Build the Graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("search", search_database)
workflow.add_node("generate", generate_response)

# Set up edges
workflow.set_entry_point("search")
workflow.add_edge("search", "generate")
workflow.add_edge("generate", END)

# Compile the graph
app = workflow.compile()

# 6. Simple Interface
def ask_question(question: str):
    """Ask a question to the Hayallah assistant"""
    # Run the workflow
    result = app.invoke({
        "question": question,
        "database_results": [],
        "context": "",
        "final_answer": "",
        "messages": []
    })
    
    return result["final_answer"]

# Test function
def test_agent():
    """Test the agent with sample questions"""
    questions = [
        "What products does Hayallah offer?",
        "When was Hayallah company established?",
        "What are Hayallah's quality standards?"
    ]
    
    for q in questions:
        print(f"\n❓ Question: {q}")
        print("-" * 50)
        answer = ask_question(q)
        print(f"🤖 Answer: {answer}")
        print("=" * 80)

if __name__ == "__main__":
    # Run a test
    test_agent()