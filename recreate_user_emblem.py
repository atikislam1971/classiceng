from PIL import Image
import numpy as np

p = r'C:/Users/Atik/.gemini/antigravity/brain/b6ae5ba3-3a0f-4e1c-a1a1-5cc73fb97b05/.user_uploaded/media_1795363319996_fee161ef.jpg'
orig = Image.open(p).convert('RGBA')
w, h = orig.size

# #BEE3F9 color: RGB(190, 227, 249)
COLOR_BEE3F9 = (190, 227, 249, 255)
# Primary Blue for border: #1897D6 or soft blue
BORDER_COLOR = (24, 151, 214, 255)

out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
orig_pix = orig.load()
out_pix = out.load()

# Squircle bounds:
# Center is (255.5, 255.5)
# The border is around radius/box [60, 60, 452, 452]
# Corner radius is ~76px
for y in range(h):
    for x in range(w):
        r, g, b, a = orig_pix[x, y]
        
        # Check if outside the squircle (background of original image is ~247, 247, 247)
        # We want everything outside the rounded squircle border to be transparent!
        # Let's check distance to rounded rectangle [60, 60, 452, 452] with r=78
        bx1, by1, bx2, by2 = 60, 60, 452, 452
        rad = 78
        
        # Determine if inside squircle
        dx = max(bx1 + rad - x, 0, x - (bx2 - rad))
        dy = max(by1 + rad - y, 0, y - (by2 - rad))
        dist_sq = dx*dx + dy*dy
        
        if dist_sq > rad * rad + 2:
            # Outside squircle -> Transparent
            continue
            
        is_border = (dist_sq > (rad - 7)**2) or (x <= bx1 + 7 or x >= bx2 - 7 or y <= by1 + 7 or y >= by2 - 7) and dist_sq <= rad*rad
        
        # White C:
        if r > 215 and g > 215 and b > 215:
            out_pix[x, y] = (255, 255, 255, 255)
        # Orange/Red Bolt:
        elif r > 200 and g < 130 and b < 80:
            out_pix[x, y] = (r, g, b, 255)
        # Burgundy background around C -> Replace with #BEE3F9!
        elif r < 130 and g < 40 and b < 80:
            out_pix[x, y] = COLOR_BEE3F9
        # Border
        elif is_border:
            # Use #1897D6 or #BEE3F9 border
            out_pix[x, y] = BORDER_COLOR
        else:
            out_pix[x, y] = COLOR_BEE3F9

out.save('assets/images/extracted_perfect_emblem.png')
print("Saved extracted_perfect_emblem.png")
