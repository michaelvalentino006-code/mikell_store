"""
Membuat gambar placeholder untuk layanan maintenance laptop/PC
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Buat folder img jika belum ada
img_folder = os.path.join(os.path.dirname(__file__), "mikell_store", "static", "img")
os.makedirs(img_folder, exist_ok=True)

# Warna palet
colors = {
    1: {"bg": "#1a1a2e", "accent": "#b8873c", "title": "Cleaning & Maintenance"},
    2: {"bg": "#16213e", "accent": "#38564c", "title": "Repaste Thermal"},
    3: {"bg": "#0f3460", "accent": "#b8873c", "title": "Hardware Upgrade"},
    4: {"bg": "#533483", "accent": "#38564c", "title": "Software Update"}
}

for i in range(1, 5):
    img = Image.new("RGB", (500, 400), color=colors[i]["bg"])
    draw = ImageDraw.Draw(img)
    
    # Draw accent rectangle
    draw.rectangle([(0, 0), (500, 80)], fill=colors[i]["accent"])
    
    # Draw service icon placeholder (simple shapes)
    if i == 1:  # Cleaning
        draw.ellipse([(150, 120), (350, 280)], outline=colors[i]["accent"], width=3)
        draw.line([(200, 150), (300, 270)], fill=colors[i]["accent"], width=2)
        draw.line([(300, 150), (200, 270)], fill=colors[i]["accent"], width=2)
    elif i == 2:  # Repaste
        draw.rectangle([(120, 140), (380, 320)], outline=colors[i]["accent"], width=3)
        draw.line([(150, 180), (350, 180)], fill=colors[i]["accent"], width=2)
        draw.line([(150, 220), (350, 220)], fill=colors[i]["accent"], width=2)
        draw.line([(150, 260), (350, 260)], fill=colors[i]["accent"], width=2)
    elif i == 3:  # Upgrade
        draw.polygon([(250, 130), (350, 280), (150, 280)], outline=colors[i]["accent"], width=3)
        draw.ellipse([(200, 200), (300, 260)], outline=colors[i]["accent"], width=2)
    elif i == 4:  # Software
        draw.rectangle([(100, 120), (400, 300)], outline=colors[i]["accent"], width=3)
        draw.line([(150, 160), (350, 160)], fill=colors[i]["accent"], width=2)
        draw.line([(150, 200), (350, 200)], fill=colors[i]["accent"], width=2)
        draw.line([(150, 240), (350, 240)], fill=colors[i]["accent"], width=2)
    
    # Add text
    try:
        # Try to use a larger font, fallback to default
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    draw.text((250, 35), colors[i]["title"], fill="white", font=font, anchor="mm")
    
    # Save image
    output_path = os.path.join(img_folder, f"service-{i}.jpeg")
    img.save(output_path, "JPEG", quality=85)
    print(f"✓ Gambar {i} dibuat: {output_path}")

print("\n✅ Semua gambar placeholder telah dibuat!")
