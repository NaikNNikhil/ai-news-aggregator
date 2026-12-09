
from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean

from app.database.connection import Base


class YouTubeVideo(Base):
    __tablename__ = "youtube_videos"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(String, unique=True, nullable=False, index=True)
    title = Column(String, nullable=False)
    url = Column(String, nullable=False)
    channel_id = Column(String, nullable=True)
    published_at = Column(DateTime(timezone=True))
    description = Column(Text, nullable=True)
    transcript = Column(Text, nullable=True)
    transcript_unavailable = Column(
        Boolean,
        default=False,
        nullable=False
    )
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )


class OpenAIArticle(Base):
    __tablename__ = "openai_articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    url = Column(String, nullable=False)
    guid = Column(String, unique=True, nullable=False, index=True)
    published_at = Column(DateTime(timezone=True))
    category = Column(String, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )


class AnthropicArticle(Base):
    __tablename__ = "anthropic_articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    url = Column(String, nullable=False)
    guid = Column(String, unique=True, nullable=False, index=True)
    published_at = Column(DateTime(timezone=True))
    category = Column(String, nullable=True)
    markdown = Column(Text, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
