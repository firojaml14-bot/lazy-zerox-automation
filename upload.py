
import os
import json
import glob

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def main():
    videos = glob.glob("videos/*.mp4")

    if not videos:
        raise FileNotFoundError("No MP4 video found")

    with open("video_metadata.txt", encoding="utf-8") as f:
        lines = f.read().splitlines()

    title = lines[0]
    description = lines[1] if len(lines) > 1 else ""

    token_data = json.loads(os.environ["YOUTUBE_TOKEN_JSON"])

    credentials = Credentials.from_authorized_user_info(
        token_data, SCOPES
    )

    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    youtube = build("youtube", "v3", credentials=credentials)

    media = MediaFileUpload(
        videos[0],
        mimetype="video/mp4",
        resumable=True
    )

    body = {
        "snippet": {
            "title": title,
            "description": description,
            "categoryId": "24"
        },
        "status": {
            "privacyStatus": "private"
        }
    }

    result = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    ).execute()

    print("Private upload successful!")
    print("Video ID:", result["id"])

if __name__ == "__main__":
    main()
