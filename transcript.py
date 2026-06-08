from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs


def extract_video_id(url):
    parsed = urlparse(url)

    if parsed.hostname in ["www.youtube.com", "youtube.com"]:
        return parse_qs(parsed.query)["v"][0]

    elif parsed.hostname == "youtu.be":
        return parsed.path[1:]

    raise ValueError("Invalid YouTube URL")


def get_transcript(url):
    video_id = extract_video_id(url)

    transcript = YouTubeTranscriptApi().fetch(video_id)

    text = " ".join(
        snippet.text
        for snippet in transcript
    )

    if not text.strip():
        raise ValueError("Transcript is empty")

    return text