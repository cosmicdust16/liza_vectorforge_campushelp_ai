from ollama import Client
from fastapi import FastAPI #creates the backend server.
from pydantic import BaseModel #validates the JSON request received from the user.
from typing import Literal #restricts the search mode to the four permitted values.
from retriever import keyword_search, semantic_search, hybrid_search

#create the fast api application
app = FastAPI(title = "CampusHelpAI")

#connect to ollama client
client = Client(host="http://localhost:11434")

#defining the incoming request format
class AskRequest(BaseModel):
    query: str
    search_mode: Literal["keyword", "semantic", "hybrid", "none"]

#create the POST /ask endpoint
# /ask is the path or address.
# POST is the type of HTTP request used to send information to

@app.post("/ask") #tells FastAPI to create a POST endpoint at the /ask address.
def ask_question(request: AskRequest): #defines the Python function that runs when someone sends a request to that endpoint.
    # Extract the question and search mode
    query = request.query
    search_mode = request.search_mode
    if search_mode == "keyword":
        sources = keyword_search(query, k=3)
    elif search_mode == "semantic":
        sources = semantic_search(query, k=3)
    elif search_mode == "hybrid":
        sources = hybrid_search(query, k=3)
    else:
        sources = []

    #build the prompt
    if search_mode == "none": #no need for context if mode is none (no RAG)
        prompt = f"Answer the student's following question: {query}"
    else:
        context = ""
        for source in sources:
            context += f"\nChunk ID: {source['id']}\nText: {source['text']}\n"
        prompt = f"""You are CampusHelp AI. Answer the student's question using ONLY the provided
        context. Cite the Chunk ID(s) used. If the answer is not in the context, reply: 'I could
        not find this information in the campus handbook.'
        CONTEXT:{context}
        STUDENT QUESTION:{query}
        """

    #Send the prompt to Gemma through Ollama
    response = client.chat(
        model="gemma4:12b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        think=False, 
        options={"num_predict": 500}
    )

    answer = response.message.content

    return{
        "answer":answer,
        "sources":sources
    }
