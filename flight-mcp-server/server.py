from mcp.server.fastmcp import FastMCP

from tools.flight_tools import register_flight_tools
from resources.flight_resources import register_flight_resources
from prompts.travel_prompts import register_travel_prompts


mcp = FastMCP("Flight Booking MCP Server")


register_flight_tools(mcp)
register_flight_resources(mcp)
register_travel_prompts(mcp)


if __name__ == "__main__":
    mcp.run(transport="stdio")