
import asyncio

from langchain.mcp import MCPAdapter
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition


MCP_SERVER_PATH = (
    r"C:\Users\HP\Desktop\Agentic_AI\Self_Learning"
    r"\HARNESS_ENGINEERING\Projects\flight-mcp-server\server.py"
)

MCP_PYTHON_PATH = (
    r"C:\Users\HP\Desktop\Agentic_AI\Self_Learning"
    r"\HARNESS_ENGINEERING\Projects\flight-mcp-server"
    r"\.venv\Scripts\python.exe"
)


async def main():

    # 1. Configure MCP server
    server_config = {
        "mcpServers": {
            "flight": {
                "command": MCP_PYTHON_PATH,
                "args": [MCP_SERVER_PATH],
            }
        }
    }

    # 2. Connect to MCP server
    async with MCPAdapter(server_config) as adapter:

        tools = await adapter.list_tools()

        print("\nDiscovered MCP tools:")
        for tool in tools:
            print(f"- {tool.name}")

        # 3. Initialize local LLM
        llm = ChatOllama(
            model="qwen3:8b",
            temperature=0,
        )

        # 4. Bind MCP tools to the LLM
        llm_with_tools = llm.bind_tools(tools)

        # 5. Define LLM node
        async def call_model(state: MessagesState):
            response = await llm_with_tools.ainvoke(
                state["messages"]
            )

            return {"messages": [response]}

        # 6. Create graph
        workflow = StateGraph(MessagesState)

        workflow.add_node("agent", call_model)
        workflow.add_node("tools", ToolNode(tools))

        # 7. Define execution flow
        workflow.add_edge(START, "agent")

        workflow.add_conditional_edges(
            "agent",
            tools_condition,
        )

        workflow.add_edge("tools", "agent")

        # 8. Compile graph
        graph = workflow.compile()

        # 9. Execute graph
        result = await graph.ainvoke(
            {
                "messages": [
                    HumanMessage(
                        content=(
                            "Find flights from Chennai to Singapore "
                            "and compare their ticket prices."
                        )
                    )
                ]
            }
        )

        print("\n========== GRAPH MESSAGE HISTORY ==========")

        for index, message in enumerate(result["messages"], start=1):
            print(f"\n--- Message {index} ---")
            print("Type:", type(message).__name__)
            print("Content:", message.content)

            # Inspect tool calls made by the LLM
            tool_calls = getattr(message, "tool_calls", None)
            if tool_calls:
                print("Tool Calls:", tool_calls)

            # Inspect responses returned by tools
            tool_name = getattr(message, "name", None)
            if tool_name:
                print("Tool Name:", tool_name)

            tool_call_id = getattr(message, "tool_call_id", None)
            if tool_call_id:
                print("Tool Call ID:", tool_call_id)

        print("\n========== FINAL ANSWER ==========")
        print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
