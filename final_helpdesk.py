import os
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq 
from phi.knowledge.text import TextKnowledgeBase
from phi.vectordb.chroma import ChromaDb
from phi.embedder.sentence_transformer import SentenceTransformerEmbedder
from phi.storage.agent.sqlite import SqlAgentStorage
from ticket_system import create_ticket, get_ticket_status

load_dotenv()

## 1. Knowledge Base Setup
knowledge_base = TextKnowledgeBase(
    path = "policy.txt",
    vector_db = ChromaDb(
        collection = "policy_docs", 
        path = "./chroma_db", 
        embedder=SentenceTransformerEmbedder(model="all-MiniLM-L6-v2", dimensions=384),
        persistent_client=True,
    )
)

## 2. Agentic Helpdesk

storage = SqlAgentStorage(table_name="agent_sessions", db_file="agent_storage.db")

agent = Agent(
    session_id = "user_1", 
    model=Groq(id="llama-3.3-70b-versatile"),
    knowledge=knowledge_base,
    tools=[create_ticket, get_ticket_status],
    storage=storage,
    show_tool_calls=True,
    add_history_to_messages = True,
    read_chat_history = True,
    markdown=True,
    description="You are an IT Helpdesk Agent. You follow policy and create tickets.",

    instructions = [ ## doubt
        "First, search the Knowledge Base to determine the 'Tier' and protocol.",
        "You MUST obtain the 'Manager Name' from the user before creating a ticket.",
        "If the user has not provided their Manager's name, ASK them for it.",
        "Do not guess the manager's name.",
        "Once you have the Issue, Tier, and Manager Name, call the 'create_ticket' tool.",
        "Give the user the Ticket ID after it is created."
        "If the user asks about an existing ticket (e.g., 'status of ticket #5'), use the 'get_ticket_status' tool."
        "If the user asks about previous topics, look at the chat history."
    ]
)

print("\n--- Agentic IT Helpdesk Started ---\n")
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    agent.print_response(user_input, stream=True)