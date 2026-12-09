
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from app.agent.schemas import DigestOutput


# Load environment variables from project root
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

# Configure Groq client using OpenAI SDK
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"


def generate_digest(article_type: str, title: str, content: str):
    """Generate a structured news digest using Groq."""

    response = client.responses.parse(
        model=MODEL,
        input=[
            {
                "role": "system",
                "content": (
                    "You are an expert news analyst, "
                    "summarizing technical articles. "
                    "Create a concise, informative title "
                    "and a summary in 2-3 sentences. "
                    "Focus on the most important information "
                    "and preserve technical accuracy."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Article type: {article_type}\n"
                    f"Original title: {title}\n"
                    f"Article content:\n{content}"
                )
            }
        ],
        text_format=DigestOutput
    )

    return response.output_parsed
