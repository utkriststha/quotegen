"""Coordinate quote retrieval, media generation, and optional publishing."""

import re
from pathlib import Path


def safe_filename(author, category):
    name = re.sub(r"[^\w.-]+", "", f"{author}_{category}", flags=re.UNICODE)
    return name.strip(".")[:150] or "quote"


def run(count=1, upload=False, title="DailyQuotes"):
    import os
    from dotenv import load_dotenv
    from quotegen.quotes import get_zen_quotes
    from quotegen.media.quote_image import create_quote_image
    from quotegen.media.download_video import download_category_video
    from quotegen.media.render import overlay_quote_on_video, get_random_audio
    from quotegen.text import extract_keywords
    from quotegen.files import delete

    load_dotenv()
    api_key = os.getenv("PEXELS_API_KEY")
    if not api_key:
        raise ValueError("Set PEXELS_API_KEY in .env before generating videos.")
    get_random_audio()  # Validate assets before making API requests.
    for directory in ("downloads", "output", "logs", "credentials"):
        Path(directory).mkdir(parents=True, exist_ok=True)

    for _ in range(count):
        quote, author, category = get_zen_quotes()
        keywords = extract_keywords(quote) if not category else []
        category = category or (keywords[0] if keywords else "quote")
        filename = safe_filename(author, category)
        image_path = f"downloads/{filename}_quote.png"
        video_path = f"downloads/{filename}_video.mp4"
        output_path = f"output/{filename}.mp4"
        download_category_video(api_key, quote, video_path)
        create_quote_image(quote, author, image_path)
        overlay_quote_on_video(video_path, image_path, output_path)
        delete([image_path, video_path])
        if upload:
            from quotegen.publishing.upload import upload_video
            upload_video(output_path, title, author, quote)
