# Neon Signs Texture Guide

## Required Textures

This mod requires textures for each neon color. Here is the complete list of texture files you need to create:

### For Neon Signs

Each color needs 6 textures + 1 inventory texture:

**For each color (blue, yellow, red, orange, brown, pink, magenta, violet, green, grey, white, black, cyan):**

1. `neon_sign_[color]_top.png` - Top view
2. `neon_sign_[color]_bottom.png` - Bottom view
3. `neon_sign_[color]_side.png` - Side views
4. `neon_sign_[color]_back.png` - Back (against the wall)
5. `neon_sign_[color]_front.png` - Front (visible face with the neon)
6. `neon_sign_[color]_inv.png` - Inventory icon

### For Neon Frames

**For each color:**

1. `neon_frame_[color]_edge.png` - Frame edges
2. `neon_frame_[color]_back.png` - Back
3. `neon_frame_[color]_front.png` - Front (transparent in the center)
4. `neon_frame_[color]_inv.png` - Inventory icon

## Total Texture Files

- **Banners:** 13 colors × 6 textures = 78 files
- **Frames:** 13 colors × 4 textures = 52 files
- **TOTAL:** 130 texture files

## Texture Specifications

### Recommended Size
- **Base Resolution:** 64x64 pixels (can be 128x128 or 256x256 for HD)
- **Format:** PNG with transparency (alpha channel)
- **Color depth:** 32-bit RGBA

### Visual Style

#### Neon Signs (`neon_sign_[color]_front.png`):

- Background: Black or very dark gray (#0a0a0a)
- Borders: Neon tube of the specified color
- Effect: Glow around the border
- Center: Semi-transparent or dark (where the text will go)
- Brightness: High contrast with a light-emitting effect

#### Neon Frames (`neon_frame_[color]_front.png`):

- Center: Completely transparent
- Borders: Neon tubes forming a rectangle
- Effect: Intense glow on the edges
- Border thickness: 4-8 pixels from each side

## How to Create Textures

### Option 1: Use GIMP (Free)

1. Open GIMP
2. Create a new 64x64 pixel image with Alpha channel
3. Black background (#000000)
4. Create a rectangle/border with the neon color
5. Apply filters:

- Filters → Light and Shadow → Glow

- Filters → Blur → Gaussian Blur
6. Export as PNG

### Option 2: Use Online Tools

- Pixlr (https://pixlr.com/es/x/)
- Photopea (https://www.photopea.com/)

### Option 3: Programmatic Code Generation

If you know Python, you can use PIL/Pillow to automatically generate the textures.

## Hexadecimal Colors for Each Neon

```python
colors = {
    'blue': '#00BFFF',
    'yellow': '#FFFF00',
    'network': '#FF0000',
    'orange': '#FF8C00',
    'brown': '#8B4513',
    'pink': '#FFB6C1',
    'magenta': '#FF00FF',
    'violet': '#8B00FF',
    'green': '#00FF00',
    'grey': '#808080',
    'white': '#FFFFFF',
    'black': '#1a1a1a',
    'cyan': '#00FFFF',
} 