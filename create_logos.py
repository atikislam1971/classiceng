import os
from PIL import Image, ImageDraw, ImageFont

# Target Color Palette
COLOR_BEE3F9 = (190, 227, 249, 255)  # Exact #BEE3F9 (Around C shape)
COLOR_WHITE = (255, 255, 255, 255)
COLOR_BOLT = (245, 80, 35, 255)      # Red-Orange Power Bolt
COLOR_TITLE_RED = (229, 37, 42, 255) # Red for CLASSIC ENGINEERING LTD
COLOR_TITLE_BRIGHT = (255, 75, 75, 255)
BLUE_PRIMARY = (24, 151, 214, 255)   # #1897D6
BORDER_COLOR = (24, 151, 214, 255)   # #1897D6 border
SLATE_MUTED = (94, 111, 115, 255)
LIGHT_SILVER = (203, 213, 225, 255)

SCALE = 4  # 4x supersampling

def create_badge(size):
    """
    Creates the exact badge matching the user's uploaded image
    with #BEE3F9 around the white 'C' shape and red-orange power bolt.
    """
    orig_path = r'C:\Users\Atik\.gemini\antigravity\brain\b6ae5ba3-3a0f-4e1c-a1a1-5cc73fb97b05\.user_uploaded\media_1795363319996_fee161ef.jpg'
    orig = Image.open(orig_path).convert('RGBA')
    w, h = orig.size
    
    # Reconstruct at original 512x512 with exact pixel mask
    bx1, by1, bx2, by2 = 60, 60, 452, 452
    rad = 78
    
    emblem = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    
    # 1. Background inside squircle: #BEE3F9
    s_mask = Image.new('L', (w, h), 0)
    s_draw = ImageDraw.Draw(s_mask)
    s_draw.rounded_rectangle([bx1, by1, bx2, by2], radius=rad, fill=255)
    emblem.paste(Image.new('RGBA', (w, h), COLOR_BEE3F9), (0, 0), s_mask)
    
    # 2. Squircle border in #1897D6
    b_mask = Image.new('L', (w, h), 0)
    b_draw = ImageDraw.Draw(b_mask)
    b_draw.rounded_rectangle([bx1, by1, bx2, by2], radius=rad, outline=255, width=7)
    emblem.paste(Image.new('RGBA', (w, h), BORDER_COLOR), (0, 0), b_mask)
    
    # 3. Extract C & Bolt strictly inside [112, 348] x [112, 402]
    c_mask = Image.new('L', (w, h), 0)
    bolt_mask = Image.new('L', (w, h), 0)
    orig_pix = orig.load()
    
    for y in range(112, 402):
        for x in range(112, 348):
            r, g, b, a = orig_pix[x, y]
            if r > 215 and g > 215 and b > 215:
                c_mask.putpixel((x, y), 255)
            elif r > 195 and g < 135 and b < 85:
                bolt_mask.putpixel((x, y), 255)
                
    # Paste White C
    emblem.paste(Image.new('RGBA', (w, h), COLOR_WHITE), (0, 0), c_mask)
    # Paste Power Bolt
    emblem.paste(Image.new('RGBA', (w, h), COLOR_BOLT), (0, 0), bolt_mask)
    
    # Crop to squircle bounds
    cropped = emblem.crop((60, 60, 453, 453))
    
    # Resize with high-quality Lanczos filter
    return cropped.resize((size, size), Image.Resampling.LANCZOS)

def make_horizontal_logo(target_path, is_dark_bg=False):
    width = 760 * SCALE
    height = 140 * SCALE
    
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Place Badge Emblem on the left
    badge_size = 110 * SCALE
    badge = create_badge(badge_size)
    badge_x = int(25 * SCALE)
    badge_y = int((height - badge_size) // 2)
    img.paste(badge, (badge_x, badge_y), badge)
    
    # Typography Setup
    font_large_path = r'C:\Windows\Fonts\segoeuib.ttf'
    font_sub_path = r'C:\Windows\Fonts\arialbd.ttf'
    
    font_title = ImageFont.truetype(font_large_path, int(39 * SCALE))
    font_sub = ImageFont.truetype(font_sub_path, int(15 * SCALE))
    font_url = ImageFont.truetype(font_sub_path, int(16 * SCALE))
    
    text_x = badge_x + badge_size + int(20 * SCALE)
    
    # Title: CLASSIC ENGINEERING LTD (Red)
    title_text = "CLASSIC ENGINEERING LTD"
    title_color = COLOR_TITLE_BRIGHT if is_dark_bg else COLOR_TITLE_RED
    title_y = int(30 * SCALE)
    draw.text((text_x, title_y), title_text, font=font_title, fill=title_color)
    
    # Subtitle: POWER & AUTOMATION • celbn.com
    sub_y = int(82 * SCALE)
    sub_text1 = "POWER & AUTOMATION"
    sub_color1 = LIGHT_SILVER if is_dark_bg else SLATE_MUTED
    draw.text((text_x, sub_y), sub_text1, font=font_sub, fill=sub_color1)
    
    bbox1 = draw.textbbox((text_x, sub_y), sub_text1, font=font_sub)
    dot_x = bbox1[2] + int(12 * SCALE)
    
    # Dot divider
    draw.text((dot_x, sub_y - int(1 * SCALE)), "•", font=font_sub, fill=BLUE_PRIMARY)
    
    # Domain: celbn.com in #1897D6
    url_x = dot_x + int(16 * SCALE)
    draw.text((url_x, sub_y - int(1 * SCALE)), "celbn.com", font=font_url, fill=BLUE_PRIMARY)
    
    final_img = img.resize((760, 140), Image.Resampling.LANCZOS)
    norm_p = os.path.normpath(target_path)
    final_img.save(norm_p, 'PNG')
    print(f"Generated {norm_p}")

def make_favicon_asset(target_path):
    size = 512
    badge = create_badge(460)
    
    fav = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    pos = ((size - 460) // 2, (size - 460) // 2)
    fav.paste(badge, pos, badge)
    norm_p = os.path.normpath(target_path)
    fav.save(norm_p, 'PNG')
    print(f"Generated {norm_p}")

make_horizontal_logo(os.path.join('assets', 'images', 'logo.png'), is_dark_bg=False)
make_horizontal_logo(os.path.join('assets', 'images', 'logo-white.png'), is_dark_bg=True)
make_favicon_asset(os.path.join('assets', 'images', 'favicon.png'))
