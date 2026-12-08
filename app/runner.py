
from app.config import YOUTUBE_CHANNELS, LOOKBACK_HOURS

from app.scrapers.youtube import YouTubeScraper
from app.scrapers.openai_news import OpenAIScraper
from app.scrapers.anthropic import AnthropicScraper


def run_pipeline():
    """Run all scrapers and collect their results."""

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

    return {
        "youtube": youtube_videos,
        "openai": openai_articles,
        "anthropic": anthropic_articles,
    }
