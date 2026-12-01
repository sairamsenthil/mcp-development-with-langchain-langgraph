
import asyncio
import sys

from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain_ollama import ChatOllama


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

    # 1. Configure the MCP server connection
    server_config = {
    "mcpServers": {
        "flight": {
            "command": MCP_PYTHON_PATH,
            "args": [MCP_SERVER_PATH],
        }
    }
}

    # 2. Connect to the MCP server and discover tools
    async with MCPAdapter(server_config) as adapter:

        tools = await adapter.list_tools()

        print("\nDiscovered MCP tools:")
        for tool in tools:
            print(f"- {tool.name}")

        # 3. Initialize the local LLM
        model = ChatOllama(
            model="qwen3:8b",
            temperature=0,
        )

        # 4. Create the LangChain agent
        agent = create_agent(
            model=model,
            tools=tools,
            system_prompt=(
                "You are a helpful flight booking assistant. "
                "Use the available flight tools to answer flight "
                "availability and flight detail questions. "
                "Never invent flight information."
            ),
        )

        # 5. Execute a user request
        response = await agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": (
                            "Find the details of flight AI101."
                        ),
                    }
                ]
            }
        )

        print("\nAgent Response:")
        print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
