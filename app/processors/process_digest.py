
from app.agent.digest_agent import generate_digest

from app.database.repository import (
    get_youtube_videos,
    get_openai_articles,
    get_anthropic_articles,
    digest_exists,
    save_digest,
)


def process_digests(limit=1):
    """Generate and save digests for collected news articles."""

    sources = [
        ("youtube", get_youtube_videos(), "transcript"),
        ("openai", get_openai_articles(), "description"),
        ("anthropic", get_anthropic_articles(), "markdown"),
    ]

    processed_count = 0

    for article_type, articles, content_field in sources:

        for article in articles:

            if limit is not None and processed_count >= limit:
                break

            if digest_exists(article.id, article_type):
                print(f"Digest already exists: {article.title}")
                continue

            content = getattr(article, content_field, None)

            if not content or not content.strip():
                print(f"Skipping empty content: {article.title}")
                continue

            try:
                print(f"\nGenerating digest: {article.title}")

                result = generate_digest(
                    article_type=article_type,
                    title=article.title,
                    content=content
                )

                save_digest(
                    article_id=article.id,
                    article_type=article_type,
                    url=article.url,
                    title=result.title,
                    summary=result.summary
                )

                processed_count += 1
                print(f"Digest saved: {result.title}")

            except Exception as error:
                print(f"Failed to process {article.title}: {error}")

        if limit is not None and processed_count >= limit:
            break

    print(f"\nTotal digests generated: {processed_count}")


if __name__ == "__main__":
    process_digests()
