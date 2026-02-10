from phi.agent import Agent
from phi.model.groq import Groq
from phi.storage.agent.sqlite import SqlAgentStorage
from phi.knowledge.text import TextKnowledgeBase
from phi.vectordb.chroma import ChromaDb
from phi.embedder.sentence_transformer import SentenceTransformerEmbedder
from phi.playground import Playground, serve_playground_app
from ticket_system import create_ticket, get_ticket_status, setup_ticket_db
from dotenv import load_dotenv

load_dotenv()

setup_ticket_db()

knowledge_base = TextKnowledgeBase(
    path="policy.txt",
    vector_db=ChromaDb(
        collection="policy_docs",
        path="./chroma_db",
        embedder=SentenceTransformerEmbedder(model="all-MiniLM-L6-v2", dimensions=384),
        persistent_client=True,
    ),
)

storage = SqlAgentStorage(table_name = "helpdesk_history", db_file="agent_storage.db")

helpdesk_agent = Agent(
    name="IT Support",
    model=Groq(id="llama-3.3-70b-versatile"),
    knowledge=knowledge_base,
    tools=[create_ticket, get_ticket_status],
    storage=storage,

    add_history_to_messages=True,
    show_tool_calls=True,
    read_chat_history=True,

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

app = Playground(agents = [helpdesk_agent]).get_app()

if __name__ == "__main__":
    serve_playground_app("helpdesk_app:app", reload=True)