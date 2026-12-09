
import json
from pathlib import Path

from app.agent.curator_agent import curate_digests
from app.agent.email_agent import generate_email
from app.database.repository import get_recent_digests
from app.services.email import format_email_html, send_email

BASE_DIR = Path(__file__).resolve().parents[2]
PROFILE_PATH = BASE_DIR / "app" / "profiles" / "user_profiles.md"


def process_email(hours=24):
    """Generate personalized AI news email content."""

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

    print("Ranking news articles...")

    curator_result = curate_digests(
        digests=json.dumps(digest_data, ensure_ascii=False),
        user_profile=user_profile
    )

    if not curator_result or not curator_result.ranked_articles:
        print("No articles were selected by the Curator Agent.")
        return

    top_articles = curator_result.ranked_articles[:10]

    print(f"Selected {len(top_articles)} articles.")

    print("Generating personalized email content...")

    email_content = generate_email(
        ranked_articles=top_articles,
        digest_data=digest_data,
        user_profile=user_profile
    )

    print("\nFormatting email into HTML...")

    html_content = format_email_html(email_content)

    subject = "Your Daily AI News Digest"

    print("\nHTML EMAIL PREVIEW")
    print("=" * 70)
    print(html_content[:2000])
    print("=" * 70)
    
    print("\nSending email through Gmail SMTP...")

    send_email(
        html_content=html_content,
        subject=subject
    )
    
    print("\n" + "=" * 70)
    print("GENERATED AI NEWS EMAIL")
    print("=" * 70)

    print(f"\n{email_content.greeting}")
    print(f"\n{email_content.introduction}")

    for rank, article in enumerate(email_content.articles, start=1):
        print(f"\n{rank}. {article.title}")
        print(f"   Relevance: {article.relevance_score}/100")
        print(f"   Summary: {article.summary}")
        print(f"   URL: {article.url}")

    print("\n" + "=" * 70)
    print(f"Total articles: {len(email_content.articles)}")
    print("=" * 70)

    return email_content


if __name__ == "__main__":
    process_email()
