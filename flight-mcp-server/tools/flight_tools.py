from mcp.server.fastmcp import FastMCP

from services.flight_service import (
    search_flights,
    get_flight_details
)

from schemas.flight_schema import FlightSearchInput


def register_flight_tools(mcp: FastMCP):

    @mcp.tool()
    def find_flights(source: str, destination: str):
        """Find available flights between two cities."""

        validated = FlightSearchInput(
            source=source,
            destination=destination
        )

        return search_flights(
            validated.source,
            validated.destination
        )

    @mcp.tool()
    def get_flight(flight_number: str):
        """Get details of a particular flight."""

        flight = get_flight_details(flight_number)

        if not flight:
            return {
                "error": "Flight not found"
            }

        return flight