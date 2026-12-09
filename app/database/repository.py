
from app.database.connection import SessionLocal
from datetime import datetime, timedelta, timezone
from app.database.models import (
    YouTubeVideo,
    OpenAIArticle,
    AnthropicArticle,
    Digest,
)

def save_youtube_video(video):
    db = SessionLocal()

    try:
        existing = db.query(YouTubeVideo).filter_by(
            video_id=video.video_id
        ).first()

        if existing:
            return existing

        db_video = YouTubeVideo(
            video_id=video.video_id,
            title=video.title,
            url=video.url,
            channel_id=getattr(video, "channel_id", None),
            published_at=video.published_at,
            description=getattr(video, "description", None),
            transcript=getattr(video, "transcript", None)
        )

        db.add(db_video)
        db.commit()
        db.refresh(db_video)

        return db_video

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def save_openai_article(article):
    db = SessionLocal()

    try:
        existing = db.query(OpenAIArticle).filter_by(
            guid=article.guid
        ).first()

        if existing:
            return existing

        db_article = OpenAIArticle(
            title=article.title,
            description=article.description,
            url=article.url,
            guid=article.guid,
            published_at=article.published_at,
            category=article.category
        )

        db.add(db_article)
        db.commit()
        db.refresh(db_article)

        return db_article

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def save_anthropic_article(article):
    db = SessionLocal()

    try:
        existing = db.query(AnthropicArticle).filter_by(
            guid=article.guid
        ).first()

        if existing:
            return existing

        db_article = AnthropicArticle(
            title=article.title,
            description=article.description,
            url=article.url,
            guid=article.guid,
            published_at=article.published_at,
            category=article.category,
            markdown=getattr(article, "markdown", None)
        )

        db.add(db_article)
        db.commit()
        db.refresh(db_article)

        return db_article

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_youtube_videos():
    db = SessionLocal()
    try:
        return db.query(YouTubeVideo).all()
    finally:
        db.close()


def get_openai_articles():
    db = SessionLocal()
    try:
        return db.query(OpenAIArticle).all()
    finally:
        db.close()


def get_anthropic_articles():
    db = SessionLocal()
    try:
        return db.query(AnthropicArticle).all()
    finally:
        db.close()


def get_anthropic_articles_without_markdown():
    db = SessionLocal()

    try:
        return db.query(AnthropicArticle).filter(
            AnthropicArticle.markdown.is_(None)
        ).all()
    finally:
        db.close()


def update_anthropic_article_markdown(article_id: int, markdown: str):
    db = SessionLocal()

    try:
        article = db.query(AnthropicArticle).filter_by(
            id=article_id
        ).first()

        if article:
            article.markdown = markdown
            db.commit()
            return article

        return None

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_youtube_videos_without_transcript():
    db = SessionLocal()

    try:
        return db.query(YouTubeVideo).filter(
            YouTubeVideo.transcript.is_(None),
            YouTubeVideo.transcript_unavailable.is_(False)
        ).all()
    finally:
        db.close()


def update_youtube_video_transcript(
    video_id: str,
    transcript: str = None,
    unavailable: bool = False
):
    db = SessionLocal()

    try:
        video = db.query(YouTubeVideo).filter_by(
            video_id=video_id
        ).first()

        if video:
            video.transcript = transcript
            video.transcript_unavailable = unavailable

            db.commit()
            return video

        return None

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def save_digest(article_id, article_type, url, title, summary):
    db = SessionLocal()

    try:
        existing = db.query(Digest).filter_by(
            article_id=article_id,
            article_type=article_type
        ).first()

        if existing:
            return existing

        digest = Digest(
            article_id=article_id,
            article_type=article_type,
            url=url,
            title=title,
            summary=summary
        )

        db.add(digest)
        db.commit()
        db.refresh(digest)

        return digest

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def digest_exists(article_id, article_type):
    db = SessionLocal()

    try:
        return db.query(Digest).filter_by(
            article_id=article_id,
            article_type=article_type
        ).first() is not None

    finally:
        db.close()

def get_recent_digests(hours=24):
    db = SessionLocal()

    try:
        cutoff_time = datetime.now(timezone.utc) - timedelta(hours=hours)

        return db.query(Digest).filter(
            Digest.created_at >= cutoff_time
        ).order_by(
            Digest.created_at.desc()
        ).all()

    finally:
        db.close()
