'''
A Single agent with multiple tools is good for simple tasks, but it may not be sufficient for complex tasks.
Managing complex tasks require more tools. Single agent can't handle too many tools it may choose the wrong tool or not choose the right tool at all.
So to solve this problem, we use Multi-Agent Architecture.
In Multi-Agent Architecture responsibility is divided among multiple subagents. Each subagent is responsible for a specific task and has its own set of tools.
Controller calls sub-agents based on the task and sub-agents call tools based on their responsibility.
User interacts with the controller agent and controller agent allocate the task to the right sub-agent.
'''
from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langgraph.graph import StateGraph, START, END, add_messages
from langchain.messages import AnyMessage, HumanMessage
from typing_extensions import TypedDict, Annotated
from langchain.chat_models import init_chat_model
from langchain_tavily import TavilySearch
from langchain.tools import tool

# State
class GraphState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

# Define model
llm = init_chat_model(
    # "groq:openai/gpt-oss-20b",
    "google_genai:gemini-3.6-flash",
    temperature=0
)

##########################
# Sub-Agent 1: Math Agent
##########################

@tool(description="Add two numbers and return the sum")
def add(a: float, b: float) -> float:
    return a + b

@tool(description="Subtract two numbers and return the difference")
def subtract(a: float, b: float) -> float:
    return a - b

@tool(description="Multiply two numbers and return the product")
def multiply(a: float, b: float) -> float:
    return a * b

@tool(description="Divide two numbers and return the quotient")
def divide(a: float, b: float) -> float:
    if b == 0:
        return "Cannot divide by zero"
    return a / b

math_agent = create_agent(
    model=llm,
    tools=[add, subtract, multiply, divide],
    state_schema=GraphState,
    system_prompt="You are a math expert. You can perform calculations using the tools provided to you and respond in plain text only."
)

##############################
# Sub-Agent 2: Research Agent
##############################

tavily_tool = TavilySearch(max_results=2)

research_agent = create_agent(
    model=llm,
    tools=[tavily_tool],
    state_schema=GraphState,
    system_prompt="You are a research specialist. Always use the TavilySearch to search for factual and recent information."
)

##########################
# Sub-agents as tools
##########################

@tool(description="Delegate math problems (add, subtract, multiply, divide) to the Math Agent.")
def math_expert(query: str) -> str:
    result = math_agent.invoke({"messages": [HumanMessage(content=query)]})
    return result["messages"][-1].text

@tool(description="Delegate questions needing factual, recent or web-searchable information to the Research Agent.")
def research_expert(query: str) -> str:
    result = research_agent.invoke({"messages": [HumanMessage(content=query)]})
    return result["messages"][-1].text

##########################
# Main Controller Agent
##########################

controller_agent = create_agent(
    model=llm,
    tools=[math_expert, research_expert],
    system_prompt=(
        "You are a controller agent. Delegate tasks to the appropriate sub-agent: "
        "math_expert for calculations, research_expert for research or information retrieval. "
        "Always respond in plain text only."
    ),
    state_schema=GraphState,
)


################
# Test Queries
################

queries = [
    "What is the sum of 15 and 25?",
    "what is the young one of a cat called?",
    "What is the temperature in Lucknow today?",
    "What is 56-12?"
]

for query in queries:
    response = controller_agent.invoke({
        "messages": [
            HumanMessage(role="user", content=query)
        ]
    })
    for message in response["messages"]:
        message.pretty_print()