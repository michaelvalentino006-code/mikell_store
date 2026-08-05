from PIL import Image, ImageDraw, ImageFont
import os

img_folder = os.path.join(os.path.dirname(__file__), 'mikell_store', 'static', 'img')
os.makedirs(img_folder, exist_ok=True)

path = os.path.join(img_folder, 'gaming.jpeg')
img = Image.new('RGB', (320, 180), color='#101820')
draw = ImageDraw.Draw(img)
try:
    font = ImageFont.truetype('arial.ttf', 36)
except Exception:
    font = ImageFont.load_default()
text = 'GAMING'
w, h = draw.textsize(text, font=font)
draw.text(((320-w)/2, (180-h)/2), text, fill='white', font=font)
img.save(path, 'JPEG', quality=85)
print('created', path)
