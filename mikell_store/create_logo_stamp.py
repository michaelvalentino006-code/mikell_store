"""
Membuat gambar logo dan stamp placeholder
"""

from PIL import Image, ImageDraw, ImageFont
import os

img_folder = os.path.join(os.path.dirname(__file__), "mikell_store", "static", "img")

# ===== LOGO PLACEHOLDER (untuk header) =====
logo = Image.new("RGB", (200, 100), color="#1a1a2e")
draw = ImageDraw.Draw(logo)

# Draw logo placeholder - laptop/computer icon
draw.rectangle([(40, 30), (160, 70)], outline="#b8873c", width=3)
draw.rectangle([(50, 35), (150, 65)], fill="#38564c")
draw.rectangle([(30, 70), (170, 75)], fill="#b8873c", width=3)
draw.polygon([(80, 75), (120, 75), (110, 85), (90, 85)], fill="#b8873c")

# Add text
try:
    font = ImageFont.truetype("arial.ttf", 14)
except:
    font = ImageFont.load_default()

draw.text((100, 10), "PC FIX SERVICE", fill="#b8873c", font=font, anchor="mm")

logo.save(os.path.join(img_folder, "logo mikel.jpeg"), "JPEG", quality=85)
print("✓ Logo placeholder dibuat")

# ===== STAMP PLACEHOLDER (untuk hero section) =====
stamp = Image.new("RGB", (300, 300), color="#efede4")
draw = ImageDraw.Draw(stamp)

# Draw circular stamp
center = (150, 150)
radius = 130
draw.ellipse([(center[0]-radius, center[1]-radius), (center[0]+radius, center[1]+radius)], 
             outline="#b8873c", width=3)

# Draw inner dashed circle
draw.ellipse([(center[0]-radius+15, center[1]-radius+15), (center[0]+radius-15, center[1]+radius-15)], 
             outline="#dcb977", width=2)

# Draw service icon in center
draw.rectangle([(80, 100), (220, 200)], outline="#1a1a2e", width=2)
draw.line([(100, 130), (200, 130)], fill="#1a1a2e", width=2)
draw.line([(100, 160), (200, 160)], fill="#1a1a2e", width=2)
draw.line([(100, 190), (200, 190)], fill="#1a1a2e", width=2)

# Add text in stamp
try:
    font_large = ImageFont.truetype("arial.ttf", 18)
    font_small = ImageFont.truetype("arial.ttf", 12)
except:
    font_large = ImageFont.load_default()
    font_small = ImageFont.load_default()

draw.text((150, 240), "PC FIX", fill="#1a1a2e", font=font_large, anchor="mm")
draw.text((150, 260), "SERVICE 2026", fill="#b8873c", font=font_small, anchor="mm")

stamp.save(os.path.join(img_folder, "stamp.jpeg"), "JPEG", quality=85)
print("✓ Stamp placeholder dibuat")

# ===== PLACEHOLDER IMAGE (fallback) =====
placeholder = Image.new("RGB", (500, 400), color="#e8e8e8")
draw = ImageDraw.Draw(placeholder)

# Draw placeholder pattern
draw.text((250, 180), "IMAGE PLACEHOLDER", fill="#999999", anchor="mm")
draw.text((250, 220), "Ganti dengan gambar asli", fill="#cccccc", anchor="mm")
draw.rectangle([(50, 50), (450, 350)], outline="#999999", width=2)

placeholder.save(os.path.join(img_folder, "placeholder.jpeg"), "JPEG", quality=85)
print("✓ Placeholder fallback dibuat")

print("\n✅ Semua gambar dibuat! (logo, stamp, service images, placeholder)")
print(f"📁 Lokasi: {img_folder}")
