import requests
import random


def download_category_video(api_key, query, output_path, max_attempts=3, attempt=1):
    url = 'https://api.pexels.com/videos/search'
    headers = {
        'Authorization': api_key,
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/58.0.3029.110 Safari/537.36"
    }
    params = {
        'query': query,
        'orientation': 'portrait',
        'size': 'large',
        'per_page': 10
    }

    try:
        response = requests.get(url, headers=headers, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

        # Check if we found any videos
        if data['total_results'] > 0:
            # Select a random video from the results
            video = random.choice(data['videos'])
            video_url = video['video_files'][0]['link']
            download_headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                              "Chrome/58.0.3029.110 Safari/537.3",
                "Referer": "https://www.pexels.com",  # Pexels might require a valid referer
                "Accept": "*/*"
            }

            # Streaming the video in chunks to avoid memory issues and incomplete downloads
            with requests.get(video_url, headers=download_headers, stream=True, timeout=60) as video_data:
                video_data.raise_for_status()  # Ensure successful request
                with open(output_path, 'wb') as f:
                    for chunk in video_data.iter_content(chunk_size=8192):  # Adjust chunk size if needed
                        if chunk:  # Filter out keep-alive new chunks
                            f.write(chunk)

            print(f'Random video downloaded to {output_path}')
        else:
            if attempt < max_attempts:
                print(f'No videos found. Retrying... (Attempt {attempt} of {max_attempts})')
                download_category_video(api_key, "scenery", output_path, max_attempts, attempt + 1)
            else:
                raise RuntimeError('No videos found after maximum attempts.')
    except requests.exceptions.RequestException as err:
        raise RuntimeError("Could not download a Pexels video.") from err
