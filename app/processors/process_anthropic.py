
from app.scrapers.anthropic import AnthropicScraper
from app.database.repository import (
    get_anthropic_articles_without_markdown,
    update_anthropic_article_markdown,
)


def process_anthropic_articles():
    scraper = AnthropicScraper()

    articles = get_anthropic_articles_without_markdown()

    print(f"Found {len(articles)} Anthropic articles without Markdown.")

    processed_count = 0

    for article in articles:
        try:
            markdown = scraper.url_to_markdown(article.url)

            if markdown:
                update_anthropic_article_markdown(
                    article.id,
                    markdown
                )
                processed_count += 1
                print(f"Processed: {article.title}")
            else:
                print(f"No Markdown extracted: {article.title}")

        except Exception as error:
            print(f"Failed to process {article.title}: {error}")

    print(f"\nTotal articles processed: {processed_count}")


if __name__ == "__main__":
    process_anthropic_articles()
