import os
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq
from phi.knowledge.text import TextKnowledgeBase
from phi.vectordb.chroma import ChromaDb
from phi.embedder.sentence_transformer import SentenceTransformerEmbedder
from phi.tools.duckduckgo import DuckDuckGo

load_dotenv()

knowledge_base = TextKnowledgeBase(
    path="policy.txt",
    vector_db=ChromaDb(
        collection="policy_docs",
        path="./chroma_db",

        embedder=SentenceTransformerEmbedder(model="all-MiniLM-L6-v2", dimensions=384),
        
        persistent_client=True,
    ),
)

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    
    knowledge=knowledge_base,
    
    tools=[DuckDuckGo()], 
    
    show_tool_calls=True,
    markdown=True,
    description="You are a smart IT Agent. You handle internal policy AND external technical research.",
    
    instructions=[
        "FIRST, always search the Knowledge Base for company policy.",
        "If the answer is in the policy, answer strictly from there.",
        "If the answer is NOT in the policy (like a specific error code or software version), use DuckDuckGo to search the web.",
        "Always cite your source (e.g., 'According to Policy' or 'According to Web Search')."
    ]
)

print("\n--- IT Helpdesk V2 (Web Enabled) ---\n")
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    agent.print_response(user_input, stream=True)