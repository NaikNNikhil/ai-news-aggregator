
from app.database.connection import SessionLocal
from app.database.models import YouTubeVideo, OpenAIArticle, AnthropicArticle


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
            published_at=video.published_at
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
