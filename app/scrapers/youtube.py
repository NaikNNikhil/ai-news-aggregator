
import feedparser
from datetime import datetime, timedelta, timezone
from typing import Optional

from pydantic import BaseModel
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
from youtube_transcript_api.proxies import WebshareProxyConfig


class Transcript(BaseModel):
    text: str


class ChannelVideo(BaseModel):
    video_id: str
    channel_id: str
    title: str
    url: str
    published_at: datetime
    description: str
    transcript: Optional[str] = None


class YouTubeScraper:

    def __init__(
        self,
        proxy_username: Optional[str] = None,
        proxy_password: Optional[str] = None
    ):
        if proxy_username and proxy_password:
            proxy_config = WebshareProxyConfig(
                proxy_username=proxy_username,
                proxy_password=proxy_password
            )
        else:
            proxy_config = None

        self.transcript_api = YouTubeTranscriptApi(
            proxy_config=proxy_config
        )

    def _get_rss_url(self, channel_id: str) -> str:
        return (
            f"https://www.youtube.com/feeds/videos.xml"
            f"?channel_id={channel_id}"
        )

    def _extract_video_id(self, video_url: str) -> str:
        if "youtube.com/watch?v=" in video_url:
            return video_url.split("v=")[1].split("&")[0]

        if "youtube.com/shorts/" in video_url:
            return video_url.split("shorts/")[1].split("?")[0]

        if "youtu.be/" in video_url:
            return video_url.split("youtu.be/")[1].split("?")[0]

        return video_url

    def get_transcript(self, video_id: str) -> Optional[Transcript]:
        try:
            transcript = self.transcript_api.fetch(video_id)

            text = " ".join(
                snippet.text for snippet in transcript.snippets
            )

            return Transcript(text=text)

        except (TranscriptsDisabled, NoTranscriptFound):
            return None

        except Exception as error:
            print(f"Could not fetch transcript for {video_id}: {error}")
            return None

    def get_latest_videos(
        self,
        channel_id: str,
        hours: int = 24
    ) -> list[ChannelVideo]:

        feed = feedparser.parse(self._get_rss_url(channel_id))

        if not feed.entries:
            return []

        cutoff_time = (
            datetime.now(timezone.utc) - timedelta(hours=hours)
        )

        videos = []

        for entry in feed.entries:

            # Skip YouTube Shorts
            if "/shorts/" in entry.link:
                continue

            published_time = datetime(
                *entry.published_parsed[:6],
                tzinfo=timezone.utc
            )

            if published_time >= cutoff_time:

                video_id = self._extract_video_id(entry.link)

                videos.append(
                    ChannelVideo(
                        video_id=video_id,
                        channel_id=channel_id,
                        title=entry.title,
                        url=entry.link,
                        published_at=published_time,
                        description=entry.get("summary", "")
                    )
                )

        return videos

    def scrape_channel(
        self,
        channel_id: str,
        hours: int = 150
    ) -> list[ChannelVideo]:

        videos = self.get_latest_videos(channel_id, hours)

        result = []

        for video in videos:

            transcript = self.get_transcript(video.video_id)

            result.append(
                video.model_copy(
                    update={
                        "transcript": (
                            transcript.text if transcript else None
                        )
                    }
                )
            )

        return result


if __name__ == "__main__":

    scraper = YouTubeScraper()

    channel_videos = scraper.scrape_channel(
        "UC_x5XG1OV2P6uZZ5FSM9Ttw",
        hours=200
    )

    for video in channel_videos:
        print("\nTitle:", video.title)
        print("Video ID:", video.video_id)
        print("Published:", video.published_at)
        print("Description:", video.description[:200])
        print(
            "Transcript:",
            video.transcript[:300] if video.transcript else "Not available"
        )
