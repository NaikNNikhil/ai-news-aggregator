
from app.scrapers.youtube import YouTubeScraper
from app.database.repository import (
    get_youtube_videos_without_transcript,
    update_youtube_video_transcript,
)


def process_youtube_videos():
    scraper = YouTubeScraper()

    videos = get_youtube_videos_without_transcript()

    print(f"Found {len(videos)} YouTube videos without transcripts.")

    processed_count = 0
    unavailable_count = 0

    for video in videos:
        try:
            transcript = scraper.get_transcript(video.video_id)

            if transcript and transcript.text:
                update_youtube_video_transcript(
                    video.video_id,
                    transcript=transcript.text,
                    unavailable=False
                )

                processed_count += 1
                print(f"Transcript extracted: {video.title}")

            else:
                update_youtube_video_transcript(
                    video.video_id,
                    transcript=None,
                    unavailable=True
                )

                unavailable_count += 1
                print(f"Transcript unavailable: {video.title}")

        except Exception as error:
            print(f"Error processing {video.title}: {error}")

    print("\nYouTube processing completed.")
    print(f"Transcripts extracted: {processed_count}")
    print(f"Transcripts unavailable: {unavailable_count}")


if __name__ == "__main__":
    process_youtube_videos()
