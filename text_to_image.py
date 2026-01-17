# ===========================================
# TEXT-TO-IMAGE GENERATOR - FIXED VERSION
# ===========================================
from PIL import Image, ImageDraw, ImageFont
import random
import os
import math

print("=" * 60)
print("🔤 TEXT-TO-IMAGE GENERATOR")
print("=" * 60)

# Make sure images folder exists
if not os.path.exists('images'):
    os.makedirs('images')

# Get text from user
user_text = input("\nEnter text for your image: ")
text_color = input("Text color? (red/blue/green/yellow/purple/orange): ")

# Color mapping
color_map = {
    'red': '#FF0000',
    'blue': '#0000FF', 
    'green': '#00FF00',
    'yellow': '#FFFF00',
    'purple': '#800080',
    'orange': '#FFA500',
    'pink': '#FFC0CB',
    'black': '#000000',
    'white': '#FFFFFF'
}

bg_color = input("Background color? (white/black/lightblue/lightgray): ")

# Create image
img_size = 800
img = Image.new('RGB', (img_size, img_size), bg_color)
draw = ImageDraw.Draw(img)

# Try to use a nice font
try:
    font = ImageFont.truetype("arial.ttf", 60)
except:
    font = ImageFont.load_default()

# Calculate text position (center)
text_bbox = draw.textbbox((0, 0), user_text, font=font)
text_width = text_bbox[2] - text_bbox[0]
text_height = text_bbox[3] - text_bbox[1]
x = (img_size - text_width) // 2
y = (img_size - text_height) // 2

# Draw main text
text_color_rgb = color_map.get(text_color.lower(), text_color)
draw.text((x, y), user_text, fill=text_color_rgb, font=font)

# Add decorative elements
for _ in range(20):
    elem_x = random.randint(0, img_size - 50)
    elem_y = random.randint(0, img_size - 50)
    size = random.randint(10, 40)
    color = random.choice(list(color_map.values()))
    
    shape = random.choice(['circle', 'star', 'square'])
    if shape == 'circle':
        draw.ellipse([elem_x, elem_y, elem_x + size, elem_y + size], 
                    fill=color, outline='white')
    elif shape == 'square':
        draw.rectangle([elem_x, elem_y, elem_x + size, elem_y + size], 
                      fill=color, outline='white')
    else:  # star
        points = []
        for i in range(5):
            angle = 2 * math.pi * i / 5 - math.pi / 2
            px = elem_x + size * math.cos(angle)
            py = elem_y + size * math.sin(angle)
            points.append((px, py))
        draw.polygon(points, fill=color, outline='white')

# Add border
draw.rectangle([0, 0, img_size - 1, img_size - 1], outline='black', width=5)

# Add footer text
draw.text((20, img_size - 40), "Generated with Python", fill='gray', font=ImageFont.load_default())

# Save with timestamp
import datetime
timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"images/text_{user_text[:10]}_{timestamp}.png".replace(" ", "_")
img.save(filename)
img.show()
print(f"✅ IMAGE SAVED SUCCESSFULLY!")
print(f"📁 File: {filename}")
print(f"📏 Size: {img_size}x{img_size} pixels")
print(f"🎨 Text: '{user_text}' in {text_color}")
print(f"🏞️  Background: {bg_color}")
print("\n✨ Open the 'images' folder to see your creation!")