from moviepy.editor import VideoFileClip, ImageClip, CompositeVideoClip, AudioFileClip
from scipy.ndimage import gaussian_filter
import os
import random


def get_random_audio(audio_dir="audios"):
    # List all files in the audio directory
    audio_files = [
        f for f in os.listdir(audio_dir)
        if os.path.isfile(os.path.join(audio_dir, f))
        and os.path.splitext(f)[1].lower() in {".mp3", ".wav", ".m4a", ".ogg"}
    ]
    if not audio_files:
        raise ValueError(f"Add a supported audio file to {audio_dir}/ before generating videos.")

    # Select a random audio file
    random_audio = random.choice(audio_files)

    return os.path.join(audio_dir, random_audio)


def blur(image):
    """ Returns a blurred (radius=2 pixels) version of the image """
    return gaussian_filter(image.astype(float), sigma=2)


def overlay_quote_on_video(video_path, quote_image_path, output_path='output_video.mp4'):
    # Load the video
    video = VideoFileClip(video_path)

    # Limit the duration of the video to a maximum of 600 seconds
    max_duration = 35  # in seconds
    if video.duration > max_duration:
        video = video.subclip(0, max_duration)

    # Load the quote image and set its size to match the video width
    quote_img = ImageClip(quote_image_path).set_duration(video.duration)
    quote_img = quote_img.resize(width=video.size[0] * 0.8)  # Resize to 80% of video width

    # Position the image at the center
    quote_img = quote_img.set_position(('center', 'center'))

    # Blur the background of the video
    # video_blurred = video.fx(vfx.blur, radius=10)
    video_blurred = video.fl_image( blur )

    # Overlay the quote image on top of the blurred video
    final_video = CompositeVideoClip([video_blurred, quote_img])

    # Resize video to (1080, 1920)
    final_video = final_video.resize((1080, 1920))

    # Get a random audio file
    audio_path = get_random_audio()

    print(audio_path)
    print(final_video.duration)

    # Load the audio file and set its duration to match the video
    audio = AudioFileClip(audio_path).set_duration(final_video.duration)

    # Set the audio to the final video
    final_video = final_video.set_audio(audio)

    # Write the result to a file
    final_video.write_videofile(output_path, codec='libx264')
