from phi.agent import Agent
from phi.model.groq import Groq
from phi.knowledge.text import TextKnowledgeBase
from phi.vectordb.chroma import ChromaDb
from phi.embedder.sentence_transformer import SentenceTransformerEmbedder

from dotenv import load_dotenv 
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

print("Loading policy document...")
knowledge_base.load(recreate=True)

# 2. Create the Agent
agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"), # Keeping the stable model
    knowledge=knowledge_base,
    show_tool_calls=True,
    markdown=True,
    description="You are an IT Helpdesk Agent. Answer strictly based on the provided policy.",
    # We make the instructions stricter to prevent generic advice
    instructions=[
        "You do NOT know how to fix laptops yourself.",
        "You only know what is written in the policy documents.",
        "If the search results are empty, say 'I cannot find that in the policy'.",
        "Always mention the 'Tier' level if found in the text."
    ]
)

# 3. Run the Chat Loop
print("\n--- IT Helpdesk Agent Started (Type 'exit' to quit) ---\n")
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    agent.print_response(user_input, stream=True)