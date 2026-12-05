
import os
import json
import glob
from datetime import datetime

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def main():
    videos = glob.glob("videos/*.mp4")

    if not videos:
        raise FileNotFoundError("No MP4 video found in videos folder")

    token_data = json.loads(os.environ["YOUTUBE_TOKEN_JSON"])

    credentials = Credentials.from_authorized_user_info(
        token_data,
        SCOPES
    )

    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    youtube = build("youtube", "v3", credentials=credentials)

    video_path = videos[0]

    body = {
        "snippet": {
            "title": "Hindi Animated Story | LAZY ZEROX",
            "description": (
                "Enjoy this Hindi animated story!\n"
                "Subscribe to LAZY ZEROX for more stories."
            ),
            "categoryId": "24"
        },
        "status": {
            "privacyStatus": "private"
        }
    }

    media = MediaFileUpload(
        video_path,
        mimetype="video/mp4",
        resumable=True
    )

    result = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    ).execute()

    print("Private video uploaded successfully!")
    print("Video ID:", result["id"])

if __name__ == "__main__":
    main()
  
