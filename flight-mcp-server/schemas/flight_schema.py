from pydantic import BaseModel, Field


class FlightSearchInput(BaseModel):

    source: str = Field(min_length=2)
    destination: str = Field(min_length=2)