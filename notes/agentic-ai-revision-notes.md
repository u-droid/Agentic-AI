# Agentic AI Revision Notes

This file brings together the main concepts from the project so they are easier to revise later. Use it as a quick reference before interviews, project work, or deeper study.

---

## 1) LangChain Fundamentals

### What LangChain is
LangChain is a framework for building LLM-powered apps. It helps you:
- connect to models
- structure prompts
- parse outputs
- add memory and tools
- build chains and agents

### Core idea
A typical LangChain app is a pipeline:
1. User input arrives
2. Prompt template formats the request
3. Model generates output
4. Output parser converts it into a usable object
5. The result is returned to the app or another step

### Common building blocks
- PromptTemplate / ChatPromptTemplate: turns raw input into a model-friendly prompt
- LLM / ChatModel: the model provider interface
- OutputParser: converts text output into Python objects or strings
- Runnable / chain: a composable pipeline step
- Tools: functions the model can call to perform actions

### Typical pattern
```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("user", "{question}")
])

model = init_chat_model(model="groq:openai/gpt-oss-20b")
chain = prompt | model | StrOutputParser()

answer = chain.invoke({"question": "Explain LangChain in one paragraph."})
```

### Revision tips
- Prompt templates keep logic cleaner than hardcoding strings.
- Chains let you compose logic as a pipeline with `|`.
- Output parsers are important when the model output must be structured and predictable.

---

## 2) OpenAI + LangChain

### Why this matters
OpenAI models are one of the easiest ways to start with LangChain. They are used for chat completions, reasoning, and structured output tasks.

### Setup pattern
```python
import os
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
```

### Typical LangChain usage
- use `ChatOpenAI` for chat-capable models
- use prompt templates for instructions
- use output parsers to convert model output into Python objects

### Best practices
- separate secrets from code
- keep model parameters explicit, especially `temperature`
- trace runs with LangSmith if needed
- use structured outputs for machine-readable results

### Key concept
A model is not just a text generator; it is part of a workflow where prompt design, parsing, and tool use affect the final result.

---

## 3) Ollama (Local Models)

### Why use Ollama
Ollama lets you run LLMs locally without relying on cloud APIs. This is useful for:
- privacy
- offline experiments
- low-cost prototyping
- local testing of prompts and tools

### Typical setup
```python
from langchain_ollama import ChatOllama

model = ChatOllama(model="llama3.1:8b")
```

### Important notes
- Local models are great for testing ideas, but they may be slower and less capable than hosted models.
- Some models do not support tool calling well, so not every model is suitable for agents.
- Model naming matters; provider prefixes sometimes need to be explicit.

### Example
```python
model = "ollama:llama3.1:8b"
```
The `ollama:` prefix tells LangChain which provider to use.

### Revision takeaway
Ollama is useful when you want local control, experimentation, or rapid iteration without internet-dependent services.

---

## 4) Groq Integration

### Why Groq is popular
Groq offers fast inference and is often used for quick, low-latency interactions in agent and chatbot workflows.

### Typical usage
```python
from langchain_groq import ChatGroq

model = ChatGroq(model="llama-3.1-8b-instant")
```

### Why it is useful in this project
Groq was used for:
- chat completion examples
- LangGraph model nodes
- tool-calling examples
- rapid iteration in notebooks

### Key learning
Provider-specific integrations are usually plug-and-play once the package is installed and the API key is configured.

### Common pitfalls
- wrong model name
- missing API key
- using provider-specific syntax incorrectly

---

## 5) LangServe

### What LangServe is
LangServe is used to expose a LangChain app as an API endpoint. It helps you serve a chain or agent with a simple interface.

### Typical flow
1. Define the chain or app
2. Export it with LangServe
3. Run a server
4. Call it from a frontend or client

### Minimal pattern
```python
# serve.py
from fastapi import FastAPI
from langserve import add_routes

app = FastAPI()
add_routes(app, chain)
```

### Client pattern
```python
import requests

response = requests.post(
    "http://localhost:8000/invoke",
    json={"input": {"question": "What is LangChain?"}}
)
```

### Why it matters
It turns a prototype into a deployable service that can be used by apps or dashboards.

### Revision takeaway
LangServe is about making your chain accessible over HTTP, not about changing the core model logic.

---

## 6) Chat History and Memory

### Why memory matters
Without memory, a model sees each message as a brand-new request. Chat history adds context and continuity.

### Key concept
Conversation memory stores prior turns so the model can respond with context.

### Common patterns
- in-memory chat history
- persisted chat history in a DB
- session-based memory per user

### Typical usage
```python
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
```

### Important idea
A chain with memory receives both the current user input and the previous interaction history.

### Common warnings in modern LangChain
- `RunnableWithMessageHistory` is being phased out in some patterns
- LangGraph persistence is increasingly preferred for durable conversational state

### Revision takeaway
Chat memory is essential for assistants that need to remember what the user said previously.

---

## 7) LangChain Agents and Tools

### What an agent is
An agent is an application where an LLM decides when to call tools, how to use them, and what final answer to return.

### Agent vs chain
- chain: deterministic workflow
- agent: model-driven decision-making based on available tools

### Tool definition
A tool is a Python function that the model can call. It should be:
- clear in name
- well documented
- easy to reason about
- constrained to useful actions

```python
from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """Return the current weather for a city."""
    return f"The weather in {city} is sunny and 25C."
```

### Agent flow
1. Model receives user request
2. Model decides whether a tool is needed
3. Tool is called
4. Result is sent back to the model
5. Final response is generated

### Important notes
- not every model supports tool calling
- models may make poor tool choices if prompts are unclear
- tool descriptions matter a lot

### Revision tip
Think of tools as the model’s “available actions,” not as a replacement for reasoning.

---

## 8) LangChain Messages

### Why messages matter
Messages are the format used in chat-based LLM apps. They are structured turns between user, AI, system, and tool outputs.

### Main message types
- HumanMessage: user input
- AIMessage: model output
- SystemMessage: instructions to the model
- ToolMessage: tool output

```python
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
```

### Why this matters
Messages keep multi-turn conversations coherent and let the model understand sequencing and context.

### Common pattern
```python
messages = [
    SystemMessage(content="You are a careful assistant."),
    HumanMessage(content="Explain the concept of messages in LangChain.")
]
```

### Revision takeaway
Message objects are the conversation abstraction that many LangChain components expect.

---

## 9) Structured Output

### Purpose
Structured output converts model text into predictable Python objects, like dictionaries or Pydantic models.

### Why this is important
LLMs are naturally text-based, but apps need data with a stable schema.

### Typical pattern
- define a schema or model
- ask the model to return JSON or typed output
- parse result into Python objects

### Example concept
```python
from pydantic import BaseModel

class Answer(BaseModel):
    summary: str
    confidence: float
```

### Benefit
This reduces parsing errors and makes downstream code easier to build.

### Revision takeaway
Structured output bridges the gap between LLM “language” and application “data structures.”

---

## 10) Middleware in LangChain Agents

### What middleware does
Middleware wraps the agent and lets you inspect or modify behavior around model calls and tool calls.

### Use cases
- log requests
- validate inputs
- add approval checks
- summarize long conversations
- block unsafe actions

### Typical roles
- pre-model middleware: runs before model call
- post-model middleware: runs after model output is returned
- tool guardrails: intercept or validate tool usage

### Key idea
Middleware is a cross-cutting layer. It is useful when the same policy should apply to many steps in the agent workflow.

### Revision takeaway
Tools do actions; middleware applies rules and policies around the agent lifecycle.

---

## 11) Human-in-the-Loop (HITL)

### Why use it
Some operations are sensitive or risky, such as:
- sending an email
- deleting records
- making purchases
- granting access

### Pattern
The agent pauses before a risky tool call and asks for human approval.

### Flow
1. Agent decides to call a tool
2. Middleware interrupts execution
3. Human approves or rejects
4. Agent resumes from the saved state

### Key learning
HITL creates a safe approval boundary between autonomous AI and sensitive actions.

### Revision takeaway
For real-world systems, an autonomous agent should not always be trusted to act without oversight.

---

## 12) LangGraph Basics

### What LangGraph is
LangGraph is a graph-based framework for building stateful, multi-step LLM workflows.

### Core idea
Instead of a single linear chain, you model a workflow as nodes and edges.

### Key building blocks
- StateGraph: defines the workflow graph
- START: entry point
- END: exit point
- node: a function that receives state and returns updates
- edge: transition between nodes

### Basic pattern
```python
from langgraph.graph import StateGraph, START, END

builder = StateGraph(dict)

builder.add_node("first", lambda state: {"message": "hello"})
builder.add_edge(START, "first")
builder.add_edge("first", END)

graph = builder.compile()
```

### State management
State holds data across steps. A node reads the current state and returns updates.

### Common reducer pattern
When lists need to accumulate values, use reducers.

```python
from typing import Annotated
import operator

state = {"messages": []}
```

### add_messages reducer
For chat workflows, `add_messages` is useful because it appends new messages naturally.

```python
from langchain_core.messages import AnyMessage, HumanMessage
from langgraph.graph import add_messages

messages: Annotated[list[AnyMessage], add_messages]
```

### Tool calling in LangGraph
You can bind tools to a model and use them inside graph nodes.

```python
model_with_tools = model.bind_tools(tools)
```

### Why LangGraph is important
It helps build:
- multi-step agents
- loops and retries
- approval systems
- chat workflows
- stateful LLM applications

---

## 13) Model Integration Pattern

A common pattern across the notebooks is:

```python
from langchain.chat_models import init_chat_model

model = init_chat_model(model="groq:openai/gpt-oss-20b")
```

This abstracts provider differences. You can change the provider without rewriting the rest of the app if the API surface stays consistent.

### Revision notes
- `init_chat_model` is good for provider abstraction
- bind tools to the model when using an agent
- prefer clear provider prefixes and explicit settings

---

## 14) Prompt Engineering Essentials

### Good prompt design principles
- be explicit about task and output format
- provide context only when needed
- keep instructions precise
- ask for a specific structure when you need one

### Example
```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer in 2 bullet points. Keep it concise."),
    ("user", "{question}")
])
```

### Why this matters
Most project work is not just model selection; it is the prompt and workflow design around the model that creates useful behavior.

---

## 15) Common Mistakes to Watch For

- forgetting to set API keys
- using the wrong LangChain import pattern for the version you installed
- using a model that does not support tool calling
- hardcoding strings instead of using prompt templates
- ignoring output parsing when the app expects structured data
- forgetting memory in multi-turn conversations
- treating an agent as a simple chain when it requires decision-making and state

---

## 16) Quick Revision Checklist

Before a project or interview, be ready to explain:
- what LangChain does
- what a prompt template is
- how chains and tools differ
- what a model binding step does
- why memory matters
- what a LangGraph state graph contains
- how structured output helps building real apps
- what middleware and HITL add to agent safety

---

## 17) One-Sentence Summary

This project teaches a practical path from LLM basics to production-ready agent patterns: prompt design, provider integration, tool use, memory, structured outputs, human approval, and graph-based orchestration with LangGraph.
