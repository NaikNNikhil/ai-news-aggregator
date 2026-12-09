
from app.database.connection import engine, Base
from app.database.models import (
    YouTubeVideo,
    OpenAIArticle,
    AnthropicArticle,
    Digest,
)

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()
