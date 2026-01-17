# ====================================
# MY FIRST IMAGE GENERATOR!
# ====================================
from PIL import Image, ImageDraw
import random
import os

print("=" * 50)
print("🎨 WELCOME TO YOUR IMAGE GENERATOR!")
print("=" * 50)

# Make sure images folder exists
if not os.path.exists('images'):
    os.makedirs('images')

# Ask user for input
print("\n📐 Let's create some images!")
num_images = int(input("How many images to create? (1-10): "))
num_shapes = int(input("How many shapes per image? (5-20): "))

# Color options
colors = [
    'red', 'green', 'blue', 'yellow', 'purple', 
    'orange', 'pink', 'brown', 'gray', 'cyan'
]

print(f"\n🎯 Generating {num_images} images with {num_shapes} shapes each...")
print("⏳ Please wait...\n")

# Create each image
for image_num in range(1, num_images + 1):
    # Create blank image (600x600 pixels, white background)
    img = Image.new('RGB', (600, 600), 'white')
    draw = ImageDraw.Draw(img)
    
    # Add title text
    draw.text((10, 10), f"Image #{image_num}", fill='black')
    
    # Draw random shapes
    for shape_num in range(num_shapes):
        # Random position and size
        x1 = random.randint(0, 550)
        y1 = random.randint(30, 550)  # Start below text
        size = random.randint(30, 100)
        x2 = x1 + size
        y2 = y1 + size
        
        # Random color
        color = random.choice(colors)
        
        # Random shape type
        shape_type = random.choice(['rectangle', 'circle', 'ellipse'])
        
        if shape_type == 'rectangle':
            draw.rectangle([x1, y1, x2, y2], fill=color, outline='black')
        elif shape_type == 'circle':
            draw.ellipse([x1, y1, x2, y2], fill=color, outline='black')
        else:  # ellipse
            draw.ellipse([x1, y1, x2 + 20, y2 - 10], fill=color, outline='black')
    
    # Save the image
    filename = f'images/image_{image_num:02d}.png'
    img.save(filename)
    print(f"✅ Created: {filename}")
    
    # Show first image
    if image_num == 1:
        img.show()

print("\n" + "=" * 50)
print(f"🎊 ALL DONE! Created {num_images} images.")
print("📁 Check the 'images' folder for your creations!")
print("=" * 50)