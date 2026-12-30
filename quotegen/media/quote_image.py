from PIL import Image, ImageDraw, ImageFont, ImageOps
import textwrap


def create_quote_image(quote, author, output_path):
    # Load a font
    try:
        font = ImageFont.truetype("fonts/Roboto/Roboto-Regular.ttf", 60)
    except IOError:
        font = ImageFont.load_default()

    # Define the text with word wrapping
    wrapped_quote = textwrap.fill(quote, width=30)  # Wrap the text to fit within a specific width
    text = f'{wrapped_quote}\n\n- {author}'

    # Create a temporary image to calculate text size
    temp_img = Image.new('RGB', (1, 1), color=(255, 255, 255))
    draw = ImageDraw.Draw(temp_img)

    # Get the size of the text using textbbox
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]

    # Add padding around the text
    padding = 100
    img_width = text_width + padding * 2
    img_height = text_height + padding * 2

    # Create the actual image with calculated dimensions
    img = Image.new('RGB', (img_width, img_height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Calculate the position for centered text
    x = (img.width - text_width) / 2
    y = (img.height - text_height) / 2

    # Add text to image, centered
    draw.text((x, y), text, font=font, fill=(0, 0, 0))

    # Create a mask for rounded corners
    mask = Image.new('L', (img_width, img_height), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([(0, 0), (img_width, img_height)], radius=25, fill=255)

    # Apply the mask to create rounded corners
    img = ImageOps.fit(img, mask.size, centering=(0.5, 0.5))
    img.putalpha(mask)

    # Save the image
    img.save(output_path)
