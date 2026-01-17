# ===========================================
# ENHANCED IMAGE GENERATOR v2.0
# More features, more fun!
# ===========================================
from PIL import Image, ImageDraw, ImageFont
import random
import os
import math

print("=" * 60)
print("✨ ENHANCED IMAGE GENERATOR v2.0 ✨")
print("=" * 60)

# Make sure images folder exists
if not os.path.exists('images'):
    os.makedirs('images')

print("\n🎨 AVAILABLE PATTERNS:")
print("1. Random Shapes")
print("2. Color Gradient")
print("3. Geometric Pattern")
print("4. Abstract Art")
print("5. Color Burst")

# Get user choices
pattern_choice = int(input("\nChoose pattern (1-5): "))
num_images = int(input("How many images? (1-5): "))
image_size = int(input("Image size? (400, 600, 800): "))

colors = [
    '#FF0000', '#00FF00', '#0000FF', '#FFFF00', '#FF00FF',
    '#00FFFF', '#FFA500', '#800080', '#008000', '#000080',
    '#FFC0CB', '#A52A2A', '#808080', '#FFD700', '#4B0082'
]

print(f"\n🚀 Creating {num_images} images...")

for img_num in range(1, num_images + 1):
    # Create image with gradient background
    img = Image.new('RGB', (image_size, image_size), 'black')
    draw = ImageDraw.Draw(img)
    
    # Add cool title
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    draw.text((10, 10), f"Art #{img_num:02d}", fill='white', font=font)
    draw.text((10, 35), f"Pattern: {pattern_choice}", fill='lightgray', font=font)
    
    # Generate based on pattern choice
    if pattern_choice == 1:  # Random Shapes
        for _ in range(random.randint(15, 25)):
            x1 = random.randint(0, image_size-100)
            y1 = random.randint(60, image_size-100)
            size = random.randint(30, 120)
            shape = random.choice(['rect', 'circle', 'polygon'])
            color = random.choice(colors)
            
            if shape == 'rect':
                draw.rectangle([x1, y1, x1+size, y1+size], 
                              fill=color, outline='white', width=2)
            elif shape == 'circle':
                draw.ellipse([x1, y1, x1+size, y1+size], 
                            fill=color, outline='white', width=2)
            else:
                points = [(x1, y1), 
                         (x1+size, y1-size//2), 
                         (x1+size//2, y1+size)]
                draw.polygon(points, fill=color, outline='white', width=2)
    
    elif pattern_choice == 2:  # Color Gradient
        for y in range(60, image_size, 10):
            for x in range(0, image_size, 10):
                r = int((x / image_size) * 255)
                g = int((y / image_size) * 255)
                b = 150
                draw.rectangle([x, y, x+10, y+10], fill=(r, g, b))
    
    elif pattern_choice == 3:  # Geometric Pattern
        step = 40
        for x in range(0, image_size, step):
            for y in range(60, image_size, step):
                color_idx = (x + y) % len(colors)
                draw.rectangle([x, y, x+step, y+step], 
                              fill=colors[color_idx], 
                              outline='white', 
                              width=1)
    
    elif pattern_choice == 4:  # Abstract Art
        center_x, center_y = image_size // 2, image_size // 2
        for i in range(100):
            angle = random.random() * 2 * math.pi
            radius = random.randint(50, min(center_x, center_y) - 50)
            x = center_x + int(radius * math.cos(angle))
            y = center_y + int(radius * math.sin(angle))
            size = random.randint(10, 40)
            color = random.choice(colors)
            draw.ellipse([x-size, y-size, x+size, y+size], 
                        fill=color, outline='white', width=1)
    
    elif pattern_choice == 5:  # Color Burst
        for _ in range(200):
            x = random.randint(0, image_size)
            y = random.randint(60, image_size)
            size = random.randint(5, 25)
            color = random.choice(colors)
            draw.ellipse([x-size, y-size, x+size, y+size], fill=color)
    
    # Add border
    draw.rectangle([0, 0, image_size-1, image_size-1], 
                  outline='white', width=3)
    
    # Save the image
    filename = f'images/art_{img_num:02d}_pattern{pattern_choice}.png'
    img.save(filename)
    print(f"✅ Created: {filename}")
    
    # Show first image
    if img_num == 1:
        img.show()

print("\n" + "=" * 60)
print("🎊 GENERATION COMPLETE!")
print(f"📁 Created {num_images} images in 'images' folder")
print("💡 Try different patterns for different results!")
print("=" * 60)