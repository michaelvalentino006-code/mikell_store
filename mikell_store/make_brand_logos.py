from PIL import Image, ImageDraw, ImageFont
import os

img_folder = os.path.join(os.path.dirname(__file__), 'mikell_store', 'static', 'img')
os.makedirs(img_folder, exist_ok=True)
brands = [
    ('acer.jpeg', '#007A3D', 'ACER'),
    ('asus.jpeg', '#0057B8', 'ASUS'),
    ('lenovo.jpeg', '#000000', 'LENOVO'),
    ('hp.jpeg', '#0096D6', 'HP'),
    ('dell.jpeg', '#0066B8', 'DELL'),
]
for name, color, text in brands:
    path = os.path.join(img_folder, name)
    img = Image.new('RGB', (320, 180), color=color)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype('arial.ttf', 36)
    except Exception:
        font = ImageFont.load_default()
    w, h = draw.textsize(text, font=font)
    draw.text(((320-w)/2, (180-h)/2), text, fill='white', font=font)
    img.save(path, 'JPEG', quality=85)
    print('created', path)
