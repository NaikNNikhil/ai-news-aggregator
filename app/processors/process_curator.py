import json
from pathlib import Path

from app.agent.curator_agent import curate_digests
from app.database.repository import get_recent_digests


BASE_DIR = Path(__file__).resolve().parents[2]
PROFILE_PATH = BASE_DIR / "app" / "profiles" / "user_profiles.md"


def process_curator(hours=24):
    """Curate recent news digests based on the user profile."""

    print(f"Fetching digests from the last {hours} hours...")

    digests = get_recent_digests(hours=hours)

    if not digests:
        print("No recent digests found.")
        return

    print(f"Found {len(digests)} digests.")

    if not PROFILE_PATH.exists():
        raise FileNotFoundError(
            f"User profile not found: {PROFILE_PATH}"
        )

    user_profile = PROFILE_PATH.read_text(encoding="utf-8")

    digest_data = [
        {
            "article_id": digest.article_id,
            "article_type": digest.article_type,
            "title": digest.title,
            "url": digest.url,
            "summary": digest.summary,
        }
        for digest in digests
    ]

    print("Processing user profile...")
    print("Curating news articles...\n")

    result = curate_digests(
        digests=json.dumps(digest_data, ensure_ascii=False),
        user_profile=user_profile
    )

    print("=" * 70)
    print("PERSONALIZED AI NEWS RANKING")
    print("=" * 70)
    top_articles = result.ranked_articles[:10]

    for rank, article in enumerate(top_articles, start=1):
        print(f"\nRank: {rank}")
        print(f"Title: {article.title}")
        print(f"Source: {article.article_type}")
        print(f"Relevance Score: {article.relevance_score}/100")
        print(f"Reason: {article.reasoning}")
        print(f"URL: {article.url}")
        print("-" * 70)

    print(
        f"\nTotal articles curated: {len(top_articles)}"
    )

    return result

if __name__ == "__main__":
    process_curator()