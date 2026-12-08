
from typing import Optional
import calendar

import feedparser
import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

from datetime import datetime, timedelta, timezone
from pydantic import BaseModel
from docling.document_converter import DocumentConverter


class AnthropicArticle(BaseModel):
    title: str
    description: str
    url: str
    guid: str
    published_at: datetime
    category: Optional[str] = None


ANTHROPIC_FEEDS = {
    "news": "https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_news.xml",
    "engineering": "https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_engineering.xml",
    "research": "https://raw.githubusercontent.com/Olshansk/rss-feeds/main/feeds/feed_anthropic_research.xml",
}


class AnthropicScraper:

    def __init__(self):
        self.converter = DocumentConverter()

    def get_articles(self, hours: int = 168) -> list[AnthropicArticle]:

        now = datetime.now(timezone.utc)
        cutoff_date = now - timedelta(hours=hours)

        articles = []
        seen_guids = set()

        for feed_name, feed_url in ANTHROPIC_FEEDS.items():

            feed = feedparser.parse(feed_url)

            for entry in feed.entries:

                published_parsed = entry.get("published_parsed")

                if not published_parsed:
                    continue

                published = datetime.fromtimestamp(
                    calendar.timegm(published_parsed),
                    tz=timezone.utc
                )

                if published < cutoff_date:
                    continue

                guid = entry.get("id", entry.get("link", ""))

                # Avoid duplicate articles across feeds
                if guid in seen_guids:
                    continue

                seen_guids.add(guid)

                tags = entry.get("tags", [])

                category = (
                    tags[0].get("term")
                    if tags
                    else feed_name
                )

                article = AnthropicArticle(
                    title=entry.get("title", ""),
                    description=entry.get("summary", ""),
                    url=entry.get("link", ""),
                    guid=guid,
                    published_at=published,
                    category=category
                )

                articles.append(article)

        return articles

    def url_to_markdown(self, url: str) -> str:

        # Step 1: Try extracting the webpage using Docling
        docling_markdown = ""

        try:
            result = self.converter.convert(url)
            docling_markdown = result.document.export_to_markdown()

        except Exception:
            pass

        # Step 2: Fetch the webpage HTML
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()

        except requests.RequestException:
            # Return Docling output if HTML fetching fails
            if docling_markdown:
                return docling_markdown
            raise

        soup = BeautifulSoup(response.text, "html.parser")

        # Step 3: Locate the main article
        article_element = soup.find("article")

        if not article_element:
            if docling_markdown:
                return docling_markdown

            raise ValueError("Could not find article content on webpage.")

        # Step 4: Check whether Docling extracted the actual article
        heading = article_element.find("h1")
        article_title = heading.get_text(" ", strip=True) if heading else ""

        paragraphs = [
            p.get_text(" ", strip=True)
            for p in article_element.find_all("p")
        ]

        # Use the longest paragraph as a content check
        article_body = max(paragraphs, key=len, default="")

        docling_has_title = (
            article_title.lower() in docling_markdown.lower()
            if article_title else False
        )

        docling_has_body = (
            article_body[:100].lower() in docling_markdown.lower()
            if len(article_body) >= 100 else False
        )

        # Step 5: Return Docling output if article extraction is complete
        if docling_has_title and docling_has_body:
            return docling_markdown

        # Step 6: Fallback to BeautifulSoup + markdownify
        article_markdown = md(
            str(article_element),
            heading_style="ATX"
        )

        return article_markdown


if __name__ == "__main__":

    # Initialize scraper
    scraper = AnthropicScraper()

    # Fetch articles published within the last 7 days
    articles = scraper.get_articles(hours=168)

    print("Total articles:", len(articles))

    for i, article in enumerate(articles):
        print(i, article.title, article.url)

    # Convert the second article into Markdown
    if len(articles) > 1:

        selected_article = articles[1]

        print("\nSelected article:", selected_article.title)

        markdown = scraper.url_to_markdown(selected_article.url)

        print("\nMarkdown length:", len(markdown))
        print("\n--- FINAL MARKDOWN OUTPUT ---")
        print(markdown[:5000])

    else:
        print("Not enough articles available for testing.")
