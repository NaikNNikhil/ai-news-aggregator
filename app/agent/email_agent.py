
import os
from pathlib import Path
import json

from dotenv import load_dotenv
from openai import OpenAI

from app.agent.schemas import EmailArticle, EmailOutput

# Load environment variables from project root
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

# Configure Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"


def generate_email(ranked_articles, digest_data, user_profile):
    """Generate personalized AI news email content."""

    # Match original summaries with their ranked articles
    digest_lookup = {
        digest["url"].strip(): digest["summary"]
        for digest in digest_data
    }

    articles_with_summaries = []

    for article in ranked_articles:
        articles_with_summaries.append({
            "title": article.title,
            "url": article.url,
            "relevance_score": article.relevance_score,
            "summary": digest_lookup.get(article.url, "")
        })

    response = client.responses.parse(
        model=MODEL,
        input=[
            {
                "role": "system",
                "content": (
                    "You are an expert AI news newsletter writer. "
                    "Create a personalized daily AI news email using "
                    "the user's profile and the ranked articles. "
                    "Address the user by their name in the greeting. "
                    "Write a short, engaging introduction explaining "
                    "what the digest contains. "
                    "Preserve article titles, original summaries, "
                    "URLs, and relevance scores accurately. "
                    "Do not invent news, summaries, or URLs. "
                    "Keep articles in their original ranking order. "
                    "Return all supplied articles."
                )
            },
            {
                "role": "user",
                "content": (
                    f"User profile:\n{user_profile}\n\n"
                    f"Ranked articles with original summaries:\n"
                    f"{json.dumps(articles_with_summaries, ensure_ascii=False)}"
                )
            }
        ],
        text_format=EmailOutput
    )

    email_content = response.output_parsed

    # Rebuild article data using original database records.
    # This prevents the LLM from mixing up article summaries.
    exact_articles = []

    for article in ranked_articles:
        exact_articles.append(
            EmailArticle(
                title=article.title,
                summary=digest_lookup.get(article.url, ""),
                url=article.url,
                relevance_score=article.relevance_score
            )
        )

    return email_content.model_copy(
        update={"articles": exact_articles}
    )
