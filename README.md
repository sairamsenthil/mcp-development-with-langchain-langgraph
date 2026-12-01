# MCP Development with LangChain and LangGraph

A practical, local-first implementation of the **Model Context Protocol (MCP)** and its integration with **LangChain** and **LangGraph**.

This repository demonstrates how to build an MCP server, expose tools, resources, and prompts, and integrate those capabilities into LLM-powered applications using LangChain and LangGraph.

The projects use Python and locally hosted language models through Ollama, avoiding mandatory paid API dependencies.

## Projects

This repository contains three connected projects.

### 1. Flight MCP Server

**Location:** `projects/flight-mcp-server/`

A standalone MCP server built using FastMCP.

It exposes flight-related capabilities through the MCP protocol.

**Implemented capabilities:**

- **Tools**
  - `find_flights` – Search for flights using source and destination.
  - `get_flight` – Retrieve flight details using a flight ID.
- **Resources**
  - `flight://available-flights` – Provides available flight information.
- **Prompts**
  - `compare_flights` – Provides a reusable prompt for comparing flight options.

**Architecture:**

The MCP server separates protocol handling from the underlying flight service and organizes tools, resources, and prompts into individual modules.

### 2. Flight Agent with LangChain and MCP

**Location:** `projects/flight-langchain-agent/`

A LangChain agent that discovers and invokes tools exposed by the Flight MCP Server.

**Implemented capabilities:**

- Connects to the MCP server through `MCPAdapter`.
- Discovers MCP tools dynamically.
- Makes MCP tools available to a LangChain agent.
- Uses `ChatOllama` with a locally hosted Qwen3 model.
- Processes user requests and generates responses using tool results.

**Execution flow:**

1. User submits a flight-related question.
2. LangChain agent receives the request.
3. The LLM determines whether an MCP tool is required.
4. The selected MCP tool is executed.
5. Tool results are returned to the agent.
6. The LLM generates the final response.

### 3. Flight Agent with LangGraph and MCP

**Location:** `projects/flight-langgraph-agent/`

A graph-based agent implementation that integrates MCP tools into a LangGraph workflow.

**Implemented capabilities:**

- Connects to the MCP server through `MCPAdapter`.
- Uses `ChatOllama` with a locally hosted Qwen3 model.
- Uses `StateGraph` and `MessagesState` to manage agent execution.
- Uses `ToolNode` to execute MCP tools.
- Uses conditional routing with `tools_condition`.
- Maintains the conversation and tool execution messages in graph state.

**Execution flow:**

1. User message enters the graph.
2. The agent node invokes the LLM.
3. Conditional routing checks whether the LLM requested a tool.
4. If a tool is requested, `ToolNode` executes it.
5. Tool results are added to the message state.
6. Control returns to the agent node.
7. The agent produces the final response when no further tool execution is required.

## Architecture Overview

```text
                    User Request
                         |
             +-----------+-----------+
             |                       |
             v                       v
       LangChain Agent          LangGraph Agent
             |                       |
             +-----------+-----------+
                         |
                    MCP Adapter
                         |
                         v
                  Flight MCP Server
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
           Tools      Resources    Prompts
             |
             v
       Flight Service
             |
             v
        Mock Flight Data
```

The MCP server acts as the shared capability provider. Both LangChain and LangGraph consume the same MCP tools rather than implementing separate flight-search logic.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| FastMCP / MCP SDK | MCP server and client communication |
| LangChain | Agent creation and MCP integration |
| LangGraph | Graph-based agent orchestration |
| Ollama | Local LLM runtime |
| Qwen3 8B | Local language model |
| Pydantic | Data validation and structured schemas |

## Prerequisites

Install the following before running the projects:

- Python 3.13
- Ollama
- Qwen3 8B model

Pull the model:

```powershell
ollama pull qwen3:8b
```

Start Ollama and verify the model is available:

```powershell
ollama list
```

Each project has its own Python environment and dependency file.

## Getting Started

### 1. Clone the repository

```powershell
git clone https://github.com/sairamsenthil/mcp-development-with-langchain-langgraph.git
```

Navigate into the repository:

```powershell
cd mcp-development-with-langchain-langgraph
```

### 2. Run the Flight MCP Server

```powershell
cd projects/flight-mcp-server
```

Create and activate a virtual environment:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the server using the project's configured transport:

```powershell
python server.py
```

### 3. Run the LangChain Agent

Open a new terminal:

```powershell
cd projects/flight-langchain-agent
```

Create and activate its virtual environment:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the agent:

```powershell
python agent.py
```

### 4. Run the LangGraph Agent

Open another terminal:

```powershell
cd projects/flight-langgraph-agent
```

Create and activate its virtual environment:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the agent:

```powershell
python agent.py
```

**Important:** The LangChain and LangGraph agents launch or connect to the Flight MCP Server using their MCP server configuration. Ensure the server paths and Python executable paths are configured correctly for your local environment. Follow the configuration in each project's `agent.py`.

## Example Flight Data

The initial implementation uses mock flight data.

| Flight ID | Route | Price | Available Seats |
|---|---|---:|---:|
| AI101 | Chennai → Singapore | ₹5,500 | 24 |
| 6E202 | Chennai → Singapore | ₹6,200 | 12 |

The data is intended for demonstrating MCP tool execution and agent orchestration. It is not connected to a real airline booking system.

## Key Learning Outcomes

Through these implementations, the repository demonstrates:

- Building an MCP server with tools, resources, and prompts.
- Understanding MCP client-server communication.
- Discovering and invoking MCP tools dynamically.
- Integrating MCP capabilities with LangChain.
- Integrating MCP tools into LangGraph workflows.
- Understanding graph state, tool execution, and conditional routing.
- Running LLM-powered agents locally using Ollama.
- Separating capability providers from agent orchestration logic.

## Repository Structure

```text
mcp-development-with-langchain-langgraph/
│
├── README.md
├── .gitignore
│
└── projects/
    │
    ├── flight-mcp-server/
    │   ├── server.py
    │   ├── client.py
    │   ├── requirements.txt
    │   ├── tools/
    │   ├── resources/
    │   ├── prompts/
    │   └── services/
    │
    ├── flight-langchain-agent/
    │   ├── agent.py
    │   └── requirements.txt
    │
    └── flight-langgraph-agent/
        ├── agent.py
        └── requirements.txt
```

## Future Improvements

- Add persistent conversation memory.
- Implement more advanced tool validation and error handling.
- Introduce structured logging and observability.
- Add automated tests for MCP tools and agent workflows.
- Expand the flight service with additional capabilities.
- Explore production-ready MCP authentication and authorization.

---

**Purpose:** Agentic AI and Harness Engineering practical learning portfolio.

**Approach:** Local-first, modular, and focused on understanding the architecture behind MCP-enabled AI agents.