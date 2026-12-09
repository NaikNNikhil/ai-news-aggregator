
from pydantic import BaseModel, Field


class DigestOutput(BaseModel):
    title: str = Field(
        description="A concise and informative title for the news digest."
    )

    summary: str = Field(
        description="A clear summary of the article in 2-3 sentences."
    )


class CuratedArticle(BaseModel):
    article_id: int = Field(
        description="ID of the original article in the database."
    )

    article_type: str = Field(
        description="Source type: youtube, openai, or anthropic."
    )

    title: str = Field(
        description="Title of the selected news article."
    )

    url: str = Field(
        description="Original URL of the news article."
    )

    relevance_score: int = Field(
        ge=0,
        le=100,
        description="Relevance score based on the user profile, from 0 to 100."
    )

    reasoning: str = Field(
        description="Brief explanation of why this article is relevant."
    )


class CuratorOutput(BaseModel):
    ranked_articles: list[CuratedArticle] = Field(
        description="Articles ordered from highest to lowest relevance."
    )


class EmailArticle(BaseModel):
    title: str = Field(
        description="Title of the news article."
    )

    summary: str = Field(
        description="A concise summary of the article."
    )

    url: str = Field(
        description="Original URL of the article."
    )

    relevance_score: int = Field(
        ge=0,
        le=100,
        description="Article relevance score from the Curator Agent."
    )


class EmailOutput(BaseModel):
    greeting: str = Field(
        description="Personalized greeting addressing the user by name."
    )

    introduction: str = Field(
        description="Personalized introduction to the daily AI news digest."
    )

    articles: list[EmailArticle] = Field(
        description="Top ranked news articles with summaries and original URLs."
    )
