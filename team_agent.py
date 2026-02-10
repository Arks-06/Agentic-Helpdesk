from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

load_dotenv()

## Agent 1: Web Agent
web_agent = Agent(
    name="Web Agent",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[DuckDuckGo()],
    instructions=["Always include sources."],
    show_tool_calls=True,
    markdown=True,
)

## Agent 2: Finance Agent
finance_agent = Agent(
    name="Finance Agent",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[YFinanceTools(
        stock_price=True, 
        analyst_recommendations=True, 
        company_info=True)
    ],
    instructions=["Use tables to display data."],
    show_tool_calls=True,
    markdown=True,
)

## The Team Agent
agent_team = Agent(
    team=[web_agent, finance_agent],
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=["Always include sources", 
                  "Use tables to display data"],
    show_tool_calls=True,
    markdown=True,
)

print("\n--- Multi-Agent Team Started ---\n")
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    
    agent_team.print_response(user_input, stream=True)