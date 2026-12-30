import requests
import os
from quotegen.storage import load_tiktok_access_token


# Your TikTok API access token
access_token = load_tiktok_access_token()


# Function to query creator info
def query_creator_info():
    url = 'https://open.tiktokapis.com/v2/post/publish/creator_info/query/'
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json; charset=UTF-8'
    }
    try:
        response = requests.post(url, headers=headers)
        response.raise_for_status()
        print('Creator Info:', response.json())
    except requests.exceptions.RequestException as e:
        print(f'Error querying creator info: {e}')


# Function to initiate video post
def initiate_video_post(video_file_path, title, hashtags):
    url = 'https://open.tiktokapis.com/v2/post/publish/video/init/'
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json; charset=UTF-8'
    }

    # Get file size for chunking purposes
    file_size = os.path.getsize(video_file_path)
    chunk_size = 10000000  # 10MB chunk size in bytes
    total_chunks = file_size // chunk_size  # Calculate total chunks (rounded up)
    print(file_size)
    print(total_chunks)

    data = {
        "post_info": {
            "title": f"{title}\n {hashtags}",
            "privacy_level": "SELF_ONLY",
            "disable_duet": False,
            "disable_comment": False,
            "disable_stitch": False,
            "video_cover_timestamp_ms": 1000
        },
        "source_info": {
            "source": "FILE_UPLOAD",
            "video_size": file_size,
            "chunk_size": file_size,  # 10MB per chunk
            "total_chunk_count": 1
        }
    }

    try:
        response = requests.post(url, json=data, headers=headers)
        response.raise_for_status()

        result = response.json()
        print(result)
        publish_id = result['data']['publish_id']
        upload_url = result['data']['upload_url']
        print(f'Publish ID: {publish_id}')
        print(f'Upload URL: {upload_url}')

        # Upload the video file
        upload_video(upload_url, video_file_path)

        # Check post status after upload
        check_post_status(publish_id)

    except requests.exceptions.RequestException as e:
        if response.status_code == 400:
            print(f"400 Error: {response.json()}")
        else:
            print(f"Error: {response.json()}")
            print(f'Error initiating video post: {e}')


# Function to upload the video file to the provided upload URL
def upload_video(upload_url, video_file_path):
    headers = {
        'Content-Type': 'video/mp4'
    }

    # Read the video file
    with open(video_file_path, 'rb') as file:
        file_data = file.read()

    content_range = f'bytes 0-{len(file_data)-1}/{len(file_data)}'
    headers['Content-Range'] = content_range

    try:
        response = requests.put(upload_url, headers=headers, data=file_data)
        response.raise_for_status()
        print('Video upload successful!')
    except requests.exceptions.RequestException as e:
        print(f'Error uploading video: {e}')


# Function to check post status
def check_post_status(publish_id):
    url = 'https://open.tiktokapis.com/v2/post/publish/status/fetch/'
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json; charset=UTF-8'
    }
    data = {
        "publish_id": publish_id
    }
    try:
        response = requests.post(url, json=data, headers=headers)
        response.raise_for_status()
        print('Post Status:', response.json())
    except requests.exceptions.RequestException as e:
        print(f'Error checking post status: {e}')


# Execute the TikTok upload process
def upload_tiktok(video_file_path, title, hashtags):
    # Step 1: Optionally query the creator info
    query_creator_info()

    # Step 2: Initiate the video post
    initiate_video_post(video_file_path, title, hashtags)
