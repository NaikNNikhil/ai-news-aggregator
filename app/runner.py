
from app.config import YOUTUBE_CHANNELS, LOOKBACK_HOURS

from app.scrapers.youtube import YouTubeScraper
from app.scrapers.openai_news import OpenAIScraper
from app.scrapers.anthropic import AnthropicScraper

from app.database.repository import (
    save_youtube_video,
    save_openai_article,
    save_anthropic_article,
)


def run_pipeline():
    """Run all scrapers, collect results, and save them to the database."""

    youtube_scraper = YouTubeScraper()
    openai_scraper = OpenAIScraper()
    anthropic_scraper = AnthropicScraper()

    youtube_videos = []

    # Fetch YouTube videos
    for channel_id in YOUTUBE_CHANNELS:
        videos = youtube_scraper.get_latest_videos(
            channel_id=channel_id,
            hours=LOOKBACK_HOURS
        )
        youtube_videos.extend(videos)

    # Fetch OpenAI articles
    openai_articles = openai_scraper.get_articles(
        hours=LOOKBACK_HOURS
    )

    # Fetch Anthropic articles
    anthropic_articles = anthropic_scraper.get_articles(
        hours=LOOKBACK_HOURS
    )

    print(f"YouTube videos collected: {len(youtube_videos)}")
    print(f"OpenAI articles collected: {len(openai_articles)}")
    print(f"Anthropic articles collected: {len(anthropic_articles)}")

    # Save YouTube videos to database
    for video in youtube_videos:
        save_youtube_video(video)

    # Save OpenAI articles to database
    for article in openai_articles:
        save_openai_article(article)

    # Save Anthropic articles to database
    for article in anthropic_articles:
        save_anthropic_article(article)

    print("\nAll collected data saved to database!")

    return {
        "youtube": youtube_videos,
        "openai": openai_articles,
        "anthropic": anthropic_articles,
    }
