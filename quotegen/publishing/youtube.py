import os
import google.auth
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors
import datetime
import json
import pickle

# YouTube API settings
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
CLIENT_SECRETS_FILE = "credentials/youtube_client_secret.json"  # Path to your youtube_client_secret.json
CREDENTIALS_PICKLE_FILE = "credentials/youtube_credentials.pickle"  # Path to store credentials


def get_authenticated_service():
    credentials = None

    # Load credentials from a file if they exist
    if os.path.exists(CREDENTIALS_PICKLE_FILE):
        with open(CREDENTIALS_PICKLE_FILE, 'rb') as token:
            credentials = pickle.load(token)

    # If no valid credentials available, authenticate user
    if not credentials or not credentials.valid:
        # if credentials and credentials.expired and credentials.refresh_token:
        if False:
            # Refresh the credentials if expired
            credentials.refresh(google.auth.transport.requests.Request())
        else:
            # Authenticate the user and save the credentials
            flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(CLIENT_SECRETS_FILE, SCOPES)
            credentials = flow.run_local_server(port=0)

        # Save the credentials for future use
        with open(CREDENTIALS_PICKLE_FILE, 'wb') as token:
            pickle.dump(credentials, token)

    return googleapiclient.discovery.build("youtube", "v3", credentials=credentials)


def upload_youtube(video_file, title, tags, description):
    youtube = get_authenticated_service()
    request_body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags,
            "categoryId": "22",  # Category ID for Shorts (can vary)
        },
        "status": {
            "privacyStatus": "public",  # Set video privacy status
        },
    }

    media_file = googleapiclient.http.MediaFileUpload(video_file, chunksize=-1, resumable=True, mimetype="video/*")

    response_upload = youtube.videos().insert(
        part="snippet,status",
        body=request_body,
        media_body=media_file
    ).execute()

    print(f"Video uploaded. Video ID: {response_upload['id']}")
    return response_upload
