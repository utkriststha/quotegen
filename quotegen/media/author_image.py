import requests
import json
from quotegen.storage import log


def download_author_image(author, api_key, cx, download_path):
    url = f"https://www.googleapis.com/customsearch/v1?key={api_key}&cx={cx}&q={author.replace(' ', '+')}+face+profile&searchType=image&num" \
          f"=10&as_rights=(cc_publicdomain%7Ccc_attribute%7Ccc_sharealike%7Ccc_nonderived).-(cc_noncommercial)&imgType=face&filetype=png"
    response = requests.get(url)
    data = json.loads(response.text)
    need_download = True
    if response.status_code == requests.codes.ok:
        for item in data['items']:
            if need_download:
                image_url = item['link']
                print(image_url)
                try:
                    response = requests.get(image_url, stream=True)
                    response.raise_for_status()
                    file_path = f"{download_path}/{author.replace(' ', '')}_Profile.png"
                    with open(file_path, 'wb') as f:
                        f.write(response.content)
                    print(f"Image downloaded: {file_path}")
                    need_download = False
                except requests.exceptions.RequestException as e:
                    print(f"Error downloading image: {e}")
                    need_download = True

    else:
        print("Error:", response.status_code, response.text)
        return None, None
