
from sqlalchemy import Column, Integer, String, Text, DateTime

from app.database.connection import Base


class YouTubeVideo(Base):
    __tablename__ = "youtube_videos"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(String, unique=True, nullable=False, index=True)
    title = Column(String, nullable=False)
    url = Column(String, nullable=False)
    published_at = Column(DateTime(timezone=True))


class OpenAIArticle(Base):
    __tablename__ = "openai_articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    url = Column(String, nullable=False)
    guid = Column(String, unique=True, nullable=False, index=True)
    published_at = Column(DateTime(timezone=True))
    category = Column(String, nullable=True)


class AnthropicArticle(Base):
    __tablename__ = "anthropic_articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    url = Column(String, nullable=False)
    guid = Column(String, unique=True, nullable=False, index=True)
    published_at = Column(DateTime(timezone=True))
    category = Column(String, nullable=True)
