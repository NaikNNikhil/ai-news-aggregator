
import markdown
import os
import smtplib
from pathlib import Path

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv

def format_email_html(email_content):
    """Convert structured email content into HTML."""

    email_markdown = f"""
# {email_content.greeting}

{email_content.introduction}

---

## Your Top AI News

"""

    for rank, article in enumerate(email_content.articles, start=1):
        email_markdown += f"""
### {rank}. {article.title}

**Relevance:** {article.relevance_score}/100

{article.summary}

[Read Full Article]({article.url})

---

"""

    html_content = markdown.markdown(
        email_markdown,
        extensions=["extra"]
    )

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
    </head>
    <body style="
        font-family: Arial, sans-serif;
        line-height: 1.6;
        color: #333333;
        max-width: 700px;
        margin: auto;
        padding: 20px;
    ">
        {html_content}
    </body>
    </html>
    """


def send_email(html_content, subject):
    """Send an HTML email using Gmail SMTP."""

    # Load environment variables from project root
    BASE_DIR = Path(__file__).resolve().parents[2]
    load_dotenv(BASE_DIR / ".env")

    sender_email = os.getenv("EMAIL_SENDER")
    app_password = os.getenv("EMAIL_PASSWORD")
    receiver_email = os.getenv("EMAIL_RECIPIENTS")

    if not sender_email or not app_password or not receiver_email:
        raise ValueError(
            "EMAIL_SENDER, EMAIL_PASSWORD, or "
            "EMAIL_RECIPIENTS not found in .env"
        )

    # Create email message
    message = MIMEMultipart("alternative")
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject

    # Attach HTML content
    message.attach(MIMEText(html_content, "html"))

    # Connect to Gmail SMTP and send
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.sendmail(
            sender_email,
            receiver_email.split(","),
            message.as_string()
        )

    print(f"Email successfully sent to {receiver_email}!")
