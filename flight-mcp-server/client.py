
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    # 1. Configure MCP server process
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["server.py"]
    )

    # 2. Establish STDIO connection
    async with stdio_client(server_params) as (read, write):

        # 3. Create MCP client session
        async with ClientSession(read, write) as session:

            # 4. Initialize connection
            await session.initialize()
            print("\nConnected to Flight MCP Server")

            # 5. Discover available tools
            tools = await session.list_tools()

            print("\nAvailable Tools:")
            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

            # 6. Discover resources
            resources = await session.list_resources()

            print("\nAvailable Resources:")
            for resource in resources.resources:
                print(f"- {resource.uri}")

            # 7. Discover prompts
            prompts = await session.list_prompts()

            print("\nAvailable Prompts:")
            for prompt in prompts.prompts:
                print(f"- {prompt.name}")

            # 8. Execute a flight search tool
            result = await session.call_tool(
                "find_flights",
                {
                    "source": "Chennai",
                    "destination": "Singapore"
                }
            )

            print("\nFlight Search Result:")
            for content in result.content:
                if hasattr(content, "text"):
                    print(content.text)

            # 9. Read available flights resource
            resource_result = await session.read_resource(
                "flight://available-flights"
            )

            print("\nResource Content:")

            for content in resource_result.contents:
                if hasattr(content, "text"):
                    print(content.text)

            # 10. Retrieve comparison prompt
            prompt_result = await session.get_prompt(
                "compare_flights",
                arguments={
                    "source": "Chennai",
                    "destination": "Singapore"
                }
            )

            print("\nRetrieved Prompt:")

            for message in prompt_result.messages:
                print("Role:", message.role)
                print("Content:", message.content.text)


if __name__ == "__main__":
    asyncio.run(main())
