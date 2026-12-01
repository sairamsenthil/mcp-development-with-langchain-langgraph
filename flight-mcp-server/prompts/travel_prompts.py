from mcp.server.fastmcp import FastMCP


def register_travel_prompts(mcp: FastMCP):

    @mcp.prompt()
    def compare_flights(source: str, destination: str):
        """Generate instructions for comparing flights."""

        return f"""
        Compare flights from {source} to {destination}.

        Evaluate:
        1. Ticket price
        2. Travel duration
        3. Available seats
        4. Departure and arrival times

        Recommend suitable options.
        """