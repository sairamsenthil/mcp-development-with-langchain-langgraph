from mcp.server.fastmcp import FastMCP

from services.flight_service import FLIGHTS


def register_flight_resources(mcp: FastMCP):

    @mcp.resource("flight://available-flights")
    def available_flights():
        """Returns the currently available flight information."""

        return FLIGHTS