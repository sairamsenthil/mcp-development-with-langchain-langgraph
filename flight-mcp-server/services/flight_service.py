FLIGHTS = [
    {
        "flight_number": "AI101",
        "source": "Chennai",
        "destination": "Singapore",
        "price": 5500,
        "available_seats": 24
    },
    {
        "flight_number": "6E202",
        "source": "Chennai",
        "destination": "Singapore",
        "price": 6200,
        "available_seats": 12
    }
]


def search_flights(source: str, destination: str):

    return [
        flight for flight in FLIGHTS
        if flight["source"].lower() == source.lower()
        and flight["destination"].lower() == destination.lower()
    ]


def get_flight_details(flight_number: str):

    for flight in FLIGHTS:
        if flight["flight_number"] == flight_number:
            return flight

    return None