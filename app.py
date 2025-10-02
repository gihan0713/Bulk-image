from flask import Flask, render_template, request, send_from_directory
import os
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

# Define the directory to store generated images
IMAGE_DIR = os.path.join('static', 'images')
if not os.path.exists(IMAGE_DIR):
    os.makedirs(IMAGE_DIR)

def generate_images(count):
    """Generates a specified number of 3000x3000 images."""
    image_filenames = []
    for i in range(count):
        # Create a 3000x3000 image with a white background
        img = Image.new('RGB', (3000, 3000), color = 'white')
        d = ImageDraw.Draw(img)

        # Add text to the image
        try:
            # Use a default font if a specific one isn't available
            font = ImageFont.truetype("arial.ttf", 150)
        except IOError:
            font = ImageFont.load_default()

        text = f"Generated Image {i+1}"
        # Calculate text size and position
        left, top, right, bottom = d.textbbox((0,0), text, font=font)
        textwidth = right - left
        textheight = bottom - top
        x = (img.width - textwidth) / 2
        y = (img.height - textheight) / 2

        d.text((x,y), text, fill=(0,0,0), font=font)

        # Save the image
        filename = f"generated_image_{i+1}.png"
        filepath = os.path.join(IMAGE_DIR, filename)
        img.save(filepath)
        image_filenames.append(filename)
    return image_filenames

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        count = int(request.form['count'])
        # Basic validation
        if not 1 <= count <= 100:
             return "Invalid number of images. Please choose a number between 1 and 100.", 400
        images = generate_images(count)
        return render_template('index.html', images=images)
    except (ValueError, KeyError):
        return "Invalid input.", 400

if __name__ == '__main__':
    app.run(debug=True)