from quotegen.text import generate_hashtags, extract_keywords, filter_hashtags
from quotegen.publishing.youtube import upload_youtube
from quotegen.publishing.tiktok import upload_tiktok


def upload_video(generate_video_path, title, author, quote):
    # Youtube
    tags = generate_hashtags(quote, author, title, ["shorts", "youtubedailyquotes"])
    description = " "

    # Tiktok
    hashtags = filter_hashtags(generate_hashtags(quote, author, title, ["fyp", "fypシviralシfypシ", "quoteoftheday"]))

    upload_tiktok(generate_video_path, title, hashtags)
    upload_youtube(generate_video_path, title, tags, description)
