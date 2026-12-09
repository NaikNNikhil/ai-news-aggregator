import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from app.agent.schemas import CuratorOutput


BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"


def curate_digests(digests, user_profile):
    """Rank news digests according to the user's interests."""

    response = client.responses.parse(
        model=MODEL,
        input=[
            {
                "role": "system",
                "content": (
                    "You are an expert AI news curator. "
                    "Evaluate each news digest against the user's profile. "
                    "Assign a relevance score from 0 to 100. "
                    "Provide a brief explanation for each score. "
                    "Return only the top 10 most relevant articles, ordered "
                    "from highest to lowest relevance. "                    "to lowest relevance. Preserve the original article "
                    "ID, article type, title, and URL exactly. "
                    "Never invent articles or metadata."
                )
            },
            {
                "role": "user",
                "content": (
                    f"User profile:\n{user_profile}\n\n"
                    f"News digests:\n{digests}"
                )
            }
        ],
        text_format=CuratorOutput
    )

    return response.output_parsed
