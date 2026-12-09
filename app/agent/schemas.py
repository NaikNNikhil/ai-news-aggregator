
from pydantic import BaseModel, Field


class DigestOutput(BaseModel):
    title: str = Field(
        description="A concise and informative title for the news digest."
    )

    summary: str = Field(
        description="A clear summary of the article in 2-3 sentences."
    )
